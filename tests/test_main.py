"""Tests that run the converter and read the PDFs it makes."""

import re
import sys
import tomllib
from pathlib import Path

import pytest
from PIL import Image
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


def test_relative_image_is_embedded(convert, tmp_path):
    Image.new("RGB", (4, 4), "red").save(tmp_path / "pic.png")

    assert len(convert("![red](pic.png)").pages[0].images) == 1


def test_palette_image_keeps_its_transparency(convert, tmp_path):
    image = Image.new("RGBA", (40, 40), (0, 0, 0, 0))
    image.paste((200, 40, 40, 128), (10, 10, 30, 30))
    image.quantize(4).save(tmp_path / "logo.png")
    assert Image.open(tmp_path / "logo.png").mode == "P"

    drawn = convert("![logo](logo.png)").pages[0].images[0].image
    assert drawn.mode == "RGBA"
    assert drawn.getpixel((0, 0))[3] == 0
    assert drawn.getpixel((20, 20)) == (200, 40, 40, 128)


def test_image_that_cannot_be_loaded_is_reported(convert, caplog):
    convert("![gone](gone.png)")

    assert "gone.png" in caplog.text


def test_missing_css_is_an_error(convert, tmp_path, capsys):
    with pytest.raises(SystemExit) as error:
        convert("# Text", "--css", "nope.css")

    assert error.value.code == 1
    assert "nope.css" in capsys.readouterr().err
    assert not (tmp_path / "doc.pdf").exists()


def test_bundled_css_is_used_from_another_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    assert main.find_css(None) == ROOT / "style.css"


def test_css_in_the_current_folder_comes_first(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "style.css").write_text("", encoding="utf-8")

    assert main.find_css(None) == Path("style.css")


def test_version_option(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["main.py", "--version"])

    with pytest.raises(SystemExit) as stopped:
        main.main()

    assert stopped.value.code == 0
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert capsys.readouterr().out.strip() == project["project"]["version"]


def test_code_is_coloured(convert):
    def colours(pdf: PdfReader) -> set[bytes]:
        content = pdf.pages[0].get_contents().get_data()
        return set(re.findall(rb"[\d.]+ [\d.]+ [\d.]+ (?:rg|scn)", content))

    plain = colours(convert("```text\ndef f(): return 'x'\n```"))
    python = colours(convert("```python\ndef f(): return 'x'\n```"))

    assert len(python) > len(plain)


def test_task_lists_and_strikethrough_are_not_raw_text(convert):
    text = text_of(convert("- [x] done\n- [ ] open\n\n~~old~~ and H~2~O"))

    assert "done" in text and "open" in text and "old" in text
    assert "[x]" not in text and "[ ]" not in text and "~~" not in text
    assert "H~2~O" in text


def test_long_code_lines_wrap_inside_the_page(convert):
    words = [f"word{number}" for number in range(60)]
    page = convert("```text\n" + " ".join(words) + "\n```").pages[0]
    lines = [line for line in page.extract_text().splitlines() if "word" in line]

    assert len(lines) > 1
    assert max(map(len, lines)) < 100


@pytest.mark.parametrize(
    ("text", "title"),
    [
        ("# Q&A for *all*\n\nText", "Q&A for all"),
        ("No heading here", "doc"),
    ],
)
def test_title(convert, text, title):
    assert convert(text).metadata.title == title
