"""Tests that run the converter and read the PDFs it makes."""

import sys
from pathlib import Path

import pytest
from pypdf import PdfReader

import main

ROOT = Path(main.__file__).parent


@pytest.fixture
def convert(tmp_path, monkeypatch):
    """Convert Markdown text through the command line and open the PDF."""

    def run(text: str, *options: str) -> PdfReader:
        source = tmp_path / "doc.md"
        output = tmp_path / "doc.pdf"
        source.write_text(text, encoding="utf-8")
        monkeypatch.setattr(
            sys, "argv", ["main.py", str(source), str(output), *options]
        )
        main.main()
        return PdfReader(output)

    return run


def text_of(pdf: PdfReader) -> str:
    return "\n".join(page.extract_text() for page in pdf.pages)


def test_text_and_tables_reach_the_pdf(convert):
    text = text_of(convert("# Report\n\nCafé ✓\n\n| A | B |\n|---|---|\n| one | two |"))

    for expected in ("Report", "Café", "one", "two"):
        assert expected in text


def test_custom_css_is_used(convert, tmp_path):
    css = tmp_path / "custom.css"
    css.write_text("@page { size: 200pt 300pt }", encoding="utf-8")

    page = convert("# Small", "--css", str(css)).pages[0]

    assert (page.mediabox.width, page.mediabox.height) == pytest.approx((200, 300))


def test_missing_input_is_an_error(tmp_path, monkeypatch, capsys):
    output = tmp_path / "out.pdf"
    monkeypatch.setattr(sys, "argv", ["main.py", "missing.md", str(output)])

    with pytest.raises(SystemExit) as error:
        main.main()

    assert error.value.code == 1
    assert "missing.md" in capsys.readouterr().err
    assert not output.exists()
