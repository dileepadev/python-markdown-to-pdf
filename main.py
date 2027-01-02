import argparse
import html
import logging
import re
import sys
from pathlib import Path

import markdown
from pygments.formatters import HtmlFormatter
from weasyprint import CSS, HTML
from weasyprint.images import RasterImage

__version__ = "0.1.2"

BUNDLED_CSS = Path(__file__).resolve().parent / "style.css"

EXTENSIONS = ["extra", "codehilite", "pymdownx.tasklist", "pymdownx.tilde"]
EXTENSION_CONFIGS = {
    # Only colour code whose language is given, rather than guessing one.
    "codehilite": {"guess_lang": False},
    # "~text~" stays as it is; only "~~text~~" is special.
    "pymdownx.tilde": {"subscript": False},
}


_init_raster_image = RasterImage.__init__


def _init_with_transparency(self, pillow_image, *args, **kwargs):
    """Keep the transparency of palette images, such as emoji and small PNGs.

    Since Pillow 13.1 it is stored where WeasyPrint 70.0 does not look for it, and
    the transparent parts get a dark color. Remove this once WeasyPrint handles it.
    """
    if pillow_image.mode == "P" and pillow_image.has_transparency_data:
        pillow_image = pillow_image.convert("RGBA")
    _init_raster_image(self, pillow_image, *args, **kwargs)


RasterImage.__init__ = _init_with_transparency


def find_css(css_path: str | None) -> Path | None:
    """Pick the CSS file: the given one, ./style.css, or the bundled one."""
    if css_path:
        if not Path(css_path).is_file():
            raise FileNotFoundError(f"CSS file not found: {css_path}")
        return Path(css_path)

    for candidate in (Path("style.css"), BUNDLED_CSS):
        if candidate.is_file():
            return candidate
    return None


def find_title(body: str, fallback: str) -> str:
    """Return the text of the first top-level heading as escaped HTML."""
    heading = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.DOTALL)
    text = re.sub(r"<[^>]+>", "", heading.group(1)).strip() if heading else ""
    return text or html.escape(fallback)


def convert_markdown_to_pdf(
    input_path: str, output_path: str, css_path: str | None = None
):
    """Converts a markdown file to a PDF file."""
    try:
        source = Path(input_path)
        md_text = source.read_text(encoding="utf-8")
        css_file = find_css(css_path)

        body = markdown.markdown(
            md_text, extensions=EXTENSIONS, extension_configs=EXTENSION_CONFIGS
        )

        full_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>{find_title(body, source.stem)}</title>
</head>
<body>
{body}
</body>
</html>
"""

        # The code colours come first, so the CSS file can override them.
        code_css = HtmlFormatter().get_style_defs(".codehilite")
        stylesheets = [CSS(string=code_css)]
        if css_file:
            stylesheets.append(CSS(filename=css_file))

        # The base URL makes relative image paths start at the Markdown file.
        HTML(string=full_html, base_url=str(source.resolve())).write_pdf(
            output_path, stylesheets=stylesheets
        )
        print(f"Successfully converted {input_path} to {output_path}")

    except Exception as e:
        print(f"Error during conversion: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert Markdown to PDF")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("input", help="Input Markdown file")
    parser.add_argument("output", help="Output PDF file")
    parser.add_argument(
        "--css",
        help="CSS file to use (default: style.css in the current folder, "
        "or else the one that comes with this tool)",
    )

    args = parser.parse_args()

    # WeasyPrint only logs what it leaves out, such as an image it cannot load.
    logging.basicConfig(level=logging.ERROR, format="Warning: %(message)s")

    convert_markdown_to_pdf(args.input, args.output, args.css)


if __name__ == "__main__":
    main()
