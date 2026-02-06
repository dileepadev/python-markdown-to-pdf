# Python Markdown to PDF

A clean and simple tool to convert Markdown files to professional-looking PDF documents using Python, [Markdown](https://python-markdown.github.io/), and [WeasyPrint](https://weasyprint.org/).

## Features

- Converts standard Markdown to PDF.
- Supports Markdown extensions (tables, code highlighting, etc.).
- Customizable styling via CSS.
- Lightweight and easy to use.

## Installation

This project uses `uv` for dependency management.

```zsh
# Synchronize dependencies
uv sync
```

Or using standard `pip`:

```zsh
# Install from the included requirements file
pip install -r requirements.txt

# Or install the packages directly:
# pip install markdown weasyprint
```

## Usage

Run the `main.py` script with the input and output filenames:

```zsh
# Using uv
uv run main.py input.md output.pdf

# Using standard python
python main.py input.md output.pdf
```

### Custom Styling

By default, the tool looks for a `style.css` file in the root directory. You can also specify a custom CSS file:

```zsh
python main.py input.md output.pdf --css custom.css
```

## Development

A `test.md` file is included to verify your setup.

```zsh
python main.py test.md test.pdf
```
