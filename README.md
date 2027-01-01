# Python Markdown to PDF

[![CI](https://github.com/dileepadev/python-markdown-to-pdf/actions/workflows/ci.yml/badge.svg)](https://github.com/dileepadev/python-markdown-to-pdf/actions/workflows/ci.yml)

A small command-line tool that converts a Markdown file to a styled PDF, using [Python-Markdown](https://python-markdown.github.io/) and [WeasyPrint](https://weasyprint.org/).

See [test.md](test.md) and the PDF made from it, [test.pdf](test.pdf).

## Features

- Tables, footnotes, definition lists, task lists and strikethrough.
- Code blocks with syntax colours, when the block names its language.
- Images, with paths relative to the Markdown file.
- Your own styling through a CSS file.
- The PDF title is taken from the first top-level heading.

## Installation

You need Python 3.12 or later, and the Pango library that WeasyPrint uses. On Debian or Ubuntu:

```zsh
sudo apt install libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0
```

For other systems, see [WeasyPrint's installation guide](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html).

Then get the code and install the Python packages with [uv](https://docs.astral.sh/uv/):

```zsh
git clone https://github.com/dileepadev/python-markdown-to-pdf.git
cd python-markdown-to-pdf
uv sync
```

Or with `pip`, in a virtual environment:

```zsh
pip install -r requirements.txt
```

## Usage

```zsh
# With uv
uv run main.py input.md output.pdf

# With Python
python main.py input.md output.pdf
```

| Option | Description |
| --- | --- |
| `--css FILE` | Use this CSS file |
| `--version` | Print the version |
| `--help` | Print the help |

If the conversion fails, the tool prints the reason and exits with code 1. If an image cannot be loaded, it prints a warning and makes the PDF without it.

### Custom Styling

One CSS file is used, the first of these that applies:

1. The file given with `--css`.
2. `style.css` in the current folder.
3. The [style.css](style.css) that comes with this tool.

Your file replaces the bundled one, so a copy of it is a good starting point. Page size and margins are set in its `@page` rule.

## Limitations

- Mermaid diagrams and maths are not rendered. They print as text.
- JavaScript in the Markdown does not run.
- EPS images are left out, with a warning. WeasyPrint stopped drawing them for security reasons.
- Only convert Markdown you trust. It can contain HTML, and images in it can load files from your computer or addresses on the network.

## Development

```zsh
uv run pytest
uv run ruff check .
uv run ruff format --check .
```

CI runs the same checks on every pull request. To see the result for yourself, convert the sample:

```zsh
uv run main.py test.md test.pdf
```

See [CONTRIBUTING.md](CONTRIBUTING.md) to contribute, and [CHANGELOG.md](CHANGELOG.md) for what has changed.

## License

[MIT](LICENSE)
