# Changelog

All notable changes to this project are documented in this file.

Changes are organized into the following categories:

- **Added:** New features or functionality introduced to the project.
- **Changed:** Modifications to existing functionality that do not add new features.
- **Fixed:** Bug fixes that resolve issues or correct unintended behavior.
- **Removed:** Features or components that have been removed from the project.

## [Unreleased]

- Changes for the next release are available in development branches.

## [v0.1.2] - 2027-01-02

Updates Pillow for security, and keeps emoji and transparent images right with the new version.

### Changed - v0.1.2

- Pillow 13.1.0 or later is required. Older versions have known security problems.

### Fixed - v0.1.2

- Emoji and PNG images with a transparent color palette had a dark box behind them when Pillow 13.1.0 was installed, as in new installs with `pip`.

## [v0.1.1] - 2027-01-01

Updates the packages this tool uses, to fix published security advisories.

### Changed - v0.1.1

- WeasyPrint 70.0 or later is required.
- EPS images are left out of the PDF, with a warning. WeasyPrint stopped drawing them because a crafted one could run code.

### Fixed - v0.1.1

- Security updates in the lock file: Pillow 13.0.0, WeasyPrint 70.0, Brotli 1.2.1 and brotlicffi 1.2.1.0. Apart from EPS images, the PDFs look the same as before.
- The checklist links in the pull request template open from a pull request.

## [v0.1.0] - 2026-12-31

The first release: a command-line tool that turns a Markdown file into a styled PDF.

### Added - v0.1.0

- Convert a Markdown file to PDF from the command line, with tables, footnotes and definition lists.
- Styling with `--css`, a `style.css` in the current folder, or the bundled `style.css`.
- Syntax colours in code blocks that name their language.
- Task lists with checkboxes, and strikethrough.
- The PDF title, from the first top-level heading or the file name.
- `--version`.
- Tests, linting and CI on Python 3.12 and 3.14.

### Changed - v0.1.0

- The bundled style has a 2 cm page margin, instead of adding 2 cm to WeasyPrint's own.

### Fixed - v0.1.0

- Images with a relative path were left out of the PDF. They now load from the Markdown file's folder, and an image that cannot be loaded gives a warning.
- A `--css` file that does not exist was ignored. It is now an error.
- The bundled `style.css` was only found when the tool ran from its own folder.
- Long lines of code were cut off at the edge of the page. They now wrap.

<!-- e.g., -->
<!-- Unreleased -->
<!-- v2.0.0 -->
<!-- v0.1.2 -->
<!-- v0.1.1 -->
<!-- v0.1.0 -->
<!-- v0.0.1 -->

[Unreleased]: https://github.com/dileepadev/python-markdown-to-pdf/branches
[v0.1.2]: https://github.com/dileepadev/python-markdown-to-pdf/releases/tag/v0.1.2
[v0.1.1]: https://github.com/dileepadev/python-markdown-to-pdf/releases/tag/v0.1.1
[v0.1.0]: https://github.com/dileepadev/python-markdown-to-pdf/releases/tag/v0.1.0
