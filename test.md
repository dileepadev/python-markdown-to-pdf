# Test Document

This is a test of the **Python Markdown to PDF** converter.

## Features

- [x] Standard Markdown
- [x] Tables
- [x] Code blocks

### Table Example

| Feature | Support |
| :--- | :--- |
| Markdown | High |
| PDF | High |
| CSS Styling | Supported |

### Code Example

```python
import markdown
from weasyprint import HTML

def convert(md_file):
    html = markdown.markdown(md_file)
    HTML(string=html).write_pdf("output.pdf")
```

### Formatting Test

- **Bold text**
- *Italic text*
- ~~Strikethrough~~
- [External Link](https://github.com)

---

> "Better documents, better life." - Someone
