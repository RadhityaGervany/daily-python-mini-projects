# File Organizer Automation

## Description

A Python automation project that organizes files into
different folders based on their file extensions.

## Features

- Automatically categorize files.
- Organize documents, images, videos, and audio.
- Support spreadsheet and code files.
- Preview file movements before applying changes.
- Prevent overwriting files with duplicate names.
- Support custom folder paths.
- Include automated unit tests.

## Technologies

- Python
- pathlib
- shutil
- argparse
- unittest

## How to Run

Preview the organization:

```bash
python organizer.py sample_files
```

Apply the organization:

```bash
python organizer.py sample_files --apply
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

## Safety

The program only processes files directly inside
the selected folder. It does not recursively process
subfolders.

Preview mode is the default. Files are only moved
when the `--apply` argument is provided.

## Learning Outcomes

- Python file handling
- Directory management
- File extensions
- Command-line arguments
- Unit testing
- Automation

## Author

RadhityaGervany
