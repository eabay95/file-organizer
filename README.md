# File Organizer

A Python command-line tool that automatically organizes
files into folders based on their extensions.

## Features

- Automatic file categorization
- Automatic destination folder creation
- Duplicate filename protection
- Dry-run preview
- Hidden file and symbolic link exclusion
- Error handling
- 22 automated unit tests
- No external dependencies

## Requirements

- Python 3.10+

## Usage

Preview changes:

```bash
python3 main.py ~/Downloads
```

Apply changes:

```bash
python3 main.py ~/Downloads --execute
```

Display help:

```bash
python3 main.py --help
```

## Supported Categories

| Category | Example Extensions |
|---|---|
| Documents | PDF, TXT, DOCX |
| Images | JPG, PNG, GIF |
| Videos | MP4, MOV, AVI |
| Audio | MP3, WAV, FLAC |
| Archives | ZIP, TAR, GZ |
| Code | PY, JS, JAVA |
| Other | Unrecognized extensions |

## Project Structure

```text
file-organizer/
├── organizer.py
├── main.py
├── test_organizer.py
├── README.md
└── .gitignore
```

## Testing

```bash
python3 -m unittest -v
```

All 22 unit tests pass.

## Technologies

- Python
- pathlib
- shutil
- argparse
- unittest
- tempfile