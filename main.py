import argparse
import sys
from pathlib import Path

import markdown
from weasyprint import CSS, HTML


def convert_markdown_to_pdf(
    input_path: str, output_path: str, css_path: str | None = None
):
    """Converts a markdown file to a PDF file."""
    try:
        # Read markdown content
        md_text = Path(input_path).read_text(encoding="utf-8")

        # Convert markdown to HTML
        # Using 'extra' for tables, 'fenced_code', etc.
        html_content = markdown.markdown(md_text, extensions=["extra", "codehilite"])

        # Wrap in basic HTML structure
        full_html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Document</title>
        </head>
        <body>
            {html_content}
        </body>
        </html>
        """

        # Prepare CSS
        stylesheets = []
        if css_path and Path(css_path).exists():
            stylesheets.append(CSS(filename=css_path))
        elif Path("style.css").exists():
            stylesheets.append(CSS(filename="style.css"))

        # Convert HTML to PDF
        HTML(string=full_html).write_pdf(output_path, stylesheets=stylesheets)
        print(f"Successfully converted {input_path} to {output_path}")

    except Exception as e:
        print(f"Error during conversion: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Convert Markdown to PDF")
    parser.version = "0.1.0"
    parser.add_argument("input", help="Input Markdown file")
    parser.add_argument("output", help="Output PDF file")
    parser.add_argument(
        "--css", help="Path to custom CSS file (defaults to style.css if present)"
    )

    args = parser.parse_args()

    convert_markdown_to_pdf(args.input, args.output, args.css)


if __name__ == "__main__":
    main()
