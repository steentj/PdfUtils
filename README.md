# PDF Utils

Small utility script that splits each input PDF page into two pages (top and bottom half) and writes a new output file.

The script scans the current folder for `*.pdf` files and creates output files named `<original>_split.pdf`.

## Requirements

- Linux, macOS, or Windows
- Python 3.12+
- `uv`

## Install uv on Linux

Install `uv` with the official installer:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Open a new terminal (or reload your shell) and verify:

```bash
uv --version
```

If `uv` is not found, add this to your shell config file (`~/.bashrc` or `~/.zshrc`):

```bash
export PATH="$HOME/.local/bin:$PATH"
```

Then restart your terminal.

## Project Setup (uv)

From the project root:

```bash
uv sync
```

This creates a virtual environment and installs dependencies from `pyproject.toml`.

## Usage

Put one or more PDF files in the project folder, then run:

```bash
uv run SplitPdf.py
```

For each input file like `example.pdf`, the script writes:

```text
example_split.pdf
```

## Notes

- Existing output files with the same name will be overwritten by `doc.save(...)` behavior.
- The script rotates each split half by 270 degrees.
