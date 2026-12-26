from pathlib import Path
import shutil

FILE_CATEGORIES = {
    "Documents": {".pdf", ".docx", ".txt", ".md", ".csv", ".xlsx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv"},
    "Audio": {".mp3", ".wav", ".flac", ".aac"},
    "Archives": {".zip", ".tar", ".gz", ".rar"},
    "Code": {".py", ".js", ".java", ".cpp", ".html", ".css"},
}


def get_category(filename: str) -> str:
    extension = Path(filename).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Other"

def create_plan(directory: str) -> list[tuple[Path, Path]]:
    root = Path(directory).expanduser().resolve()

    if not root.is_dir():
        raise NotADirectoryError(f"Invalid directory: {root}")

    plan = []

    for file in sorted(root.iterdir()):
        if not file.is_file() or file.is_symlink():
            continue

        if file.name.startswith("."):
            continue

        category = get_category(file.name)
        destination = root / category / file.name

        plan.append((file, destination))

    return plan

def resolve_collision(destination: Path) -> Path:
    candidate = destination
    counter = 1

    while candidate.exists() or candidate.is_symlink():
        candidate = destination.with_name(
            f"{destination.stem}_{counter}{destination.suffix}"
        )
        counter += 1

    return candidate

def organize_files(
    directory: str,
    dry_run: bool = True
) -> list[tuple[Path, Path]]:
    plan = create_plan(directory)
    results = []

    for source, destination in plan:
        if destination.parent.is_symlink():
            raise ValueError(f"Unsafe destination: {destination.parent}")

        destination = resolve_collision(destination)

        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(source), str(destination))

        results.append((source, destination))

    return results