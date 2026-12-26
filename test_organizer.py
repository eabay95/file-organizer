import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from organizer import (
    get_category,
    create_plan,
    resolve_collision,
    organize_files,
)


class TestCategorization(unittest.TestCase):

    def test_documents(self):
        self.assertEqual(get_category("report.pdf"), "Documents")

    def test_images(self):
        self.assertEqual(get_category("photo.png"), "Images")

    def test_videos(self):
        self.assertEqual(get_category("video.mp4"), "Videos")

    def test_audio(self):
        self.assertEqual(get_category("song.mp3"), "Audio")

    def test_archives(self):
        self.assertEqual(get_category("backup.zip"), "Archives")

    def test_code(self):
        self.assertEqual(get_category("main.py"), "Code")

    def test_unknown_extension(self):
        self.assertEqual(get_category("file.xyz"), "Other")

    def test_uppercase_extension(self):
        self.assertEqual(get_category("photo.PNG"), "Images")

    def test_no_extension(self):
        self.assertEqual(get_category("README"), "Other")


class TestOrganizer(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.root = Path(self.temp_dir.name).resolve()

    def create_file(self, filename, content="test"):
        path = self.root / filename
        path.write_text(content)
        return path

    def test_create_plan(self):
        source = self.create_file("report.pdf")

        plan = create_plan(str(self.root))

        self.assertEqual(
            plan,
            [(source, self.root / "Documents" / "report.pdf")]
        )

    def test_invalid_directory(self):
        with self.assertRaises(NotADirectoryError):
            create_plan(str(self.root / "missing"))

    def test_empty_directory(self):
        self.assertEqual(create_plan(str(self.root)), [])

    def test_skip_directories(self):
        (self.root / "folder").mkdir()

        self.assertEqual(create_plan(str(self.root)), [])

    def test_skip_hidden_files(self):
        self.create_file(".hidden")

        self.assertEqual(create_plan(str(self.root)), [])

    def test_skip_symlinks(self):
        source = self.create_file("report.pdf")
        (self.root / "link.pdf").symlink_to(source)

        self.assertEqual(len(create_plan(str(self.root))), 1)

    def test_dry_run(self):
        source = self.create_file("report.pdf")

        results = organize_files(str(self.root))

        self.assertEqual(len(results), 1)
        self.assertTrue(source.exists())
        self.assertFalse((self.root / "Documents").exists())

    def test_move_file(self):
        source = self.create_file("photo.jpg")

        organize_files(str(self.root), dry_run=False)

        self.assertFalse(source.exists())
        self.assertTrue(
            (self.root / "Images" / "photo.jpg").exists()
        )

    def test_preserve_content(self):
        self.create_file("notes.txt", "Hello world")

        organize_files(str(self.root), dry_run=False)

        destination = self.root / "Documents" / "notes.txt"

        self.assertEqual(destination.read_text(), "Hello world")

    def test_resolve_collision(self):
        destination = self.create_file("report.pdf")

        self.assertEqual(
            resolve_collision(destination),
            self.root / "report_1.pdf"
        )

    def test_duplicate_filename(self):
        folder = self.root / "Documents"
        folder.mkdir()

        (folder / "report.pdf").write_text("original")
        self.create_file("report.pdf", "new")

        organize_files(str(self.root), dry_run=False)

        self.assertEqual(
            (folder / "report.pdf").read_text(), "original"
        )
        self.assertEqual(
            (folder / "report_1.pdf").read_text(), "new"
        )

    def test_repeated_execution(self):
        self.create_file("report.pdf")

        organize_files(str(self.root), dry_run=False)
        results = organize_files(str(self.root), dry_run=False)

        self.assertEqual(results, [])

    def test_unsafe_destination(self):
        (self.root / "target").mkdir()
        (self.root / "Documents").symlink_to(
            self.root / "target"
        )

        source = self.create_file("report.pdf")

        with self.assertRaises(ValueError):
            organize_files(str(self.root), dry_run=False)

        self.assertTrue(source.exists())


if __name__ == "__main__":
    unittest.main()