# Technical Documentation Example

## Introduction

This document demonstrates how the Offline Markdown Viewer can be used for technical documentation.

## System Architecture

### Components

The application consists of several key components:

```
┌─────────────────────────────────────┐
│     Markdown Viewer Application     │
├─────────────────────────────────────┤
│  ┌──────────┐  ┌─────────────────┐ │
│  │   GUI    │  │  File Browser   │ │
│  │ (tkinter)│  │    Component    │ │
│  └──────────┘  └─────────────────┘ │
│  ┌──────────────────────────────┐  │
│  │   Markdown Parser (markdown2)│  │
│  └──────────────────────────────┘  │
│  ┌──────────────────────────────┐  │
│  │  Syntax Highlighter (Pygments)│  │
│  └──────────────────────────────┘  │
└─────────────────────────────────────┘
```

### Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| UI | tkinter | Cross-platform GUI framework |
| Parser | markdown2 | Markdown to HTML conversion |
| Highlighting | Pygments | Syntax highlighting for code |
| Language | Python 3.7+ | Core application language |

## Installation Guide

### Prerequisites

Ensure you have the following installed:

```bash
# Check Python version
python --version  # Should be 3.7 or higher

# Check pip
pip --version
```

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/Harshith073/offline-markdown-viewer.git
   cd offline-markdown-viewer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python markdown_viewer.py
   ```

## API Reference

### Main Classes

#### MarkdownViewer

The main application class that inherits from `tk.Tk`.

```python
class MarkdownViewer(tk.Tk):
    """
    Main application window for the Markdown Viewer.

    Attributes:
        current_file (str): Path to currently open file
        current_directory (str): Current working directory
        themes (dict): Available theme configurations
        mode (tk.StringVar): Current mode (edit/preview)
    """

    def __init__(self):
        """Initialize the application."""
        super().__init__()
        # Initialization code...
```

#### Key Methods

**File Operations**

```python
def open_file(self) -> None:
    """Open a single markdown file via dialog."""

def load_file(self, file_path: str) -> None:
    """
    Load a markdown file into the editor.

    Args:
        file_path: Path to the markdown file

    Raises:
        Exception: If file cannot be read
    """

def save_file(self) -> None:
    """Save the current file."""
```

**Rendering Operations**

```python
def update_preview(self) -> None:
    """
    Convert markdown to HTML and update preview.

    Uses markdown2 with multiple extras enabled for
    comprehensive markdown support.
    """

def export_html(self) -> None:
    """
    Export current markdown as standalone HTML file.

    Includes CSS styling and syntax highlighting.
    """
```

## Configuration

### Theme Configuration

Themes are defined as dictionaries with color schemes:

```python
themes = {
    "Light": {
        "bg": "#ffffff",
        "fg": "#000000",
        "editor_bg": "#ffffff",
        "editor_fg": "#000000",
        # ... more colors
    }
}
```

### Markdown Extras

The following markdown2 extras are enabled:

- `fenced-code-blocks`: GitHub-style code fencing
- `tables`: Table support
- `break-on-newline`: Line breaks
- `code-friendly`: Better code handling
- `header-ids`: Auto-generated header IDs
- `task_list`: Task list support

## Performance Considerations

### Debouncing

Preview updates are debounced to prevent excessive rendering:

```python
# Auto-update with 500ms debounce
if hasattr(self, '_update_timer'):
    self.after_cancel(self._update_timer)
self._update_timer = self.after(500, self.update_preview)
```

### Memory Management

- File tree is populated on-demand
- Preview rendering is lazy-loaded
- Large files are handled efficiently with scrolled text widgets

## Troubleshooting

### Common Issues

**Issue: Application crashes on startup**

Solution:
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

**Issue: Preview not rendering correctly**

Possible causes:
1. Invalid markdown syntax
2. Unsupported markdown feature
3. Theme conflict

Solution: Check markdown syntax and try a different theme.

### Debug Mode

Enable debug logging by modifying the code:

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
```

## Best Practices

### Documentation Writing

1. **Use descriptive headers** for better navigation
2. **Include code examples** with syntax highlighting
3. **Add tables** for structured data
4. **Use task lists** for tracking progress
5. **Include links** to related resources

### File Organization

```
project/
├── docs/
│   ├── README.md
│   ├── installation.md
│   ├── api-reference.md
│   └── troubleshooting.md
├── samples/
│   ├── example.md
│   └── technical-guide.md
└── src/
    └── markdown_viewer.py
```

## Advanced Features

### Keyboard Shortcuts

| Shortcut | Action | Context |
|----------|--------|---------|
| Ctrl+O | Open File | Global |
| Ctrl+S | Save | Editor |
| F5 | Refresh Preview | Preview |
| Ctrl+Shift+O | Open Folder | Global |

### Export Options

When exporting to HTML:

- Full HTML5 document structure
- Embedded CSS styling
- CDN-based syntax highlighting
- Responsive design
- Print-friendly formatting

## Code Examples

### Python

```python
def process_markdown(content: str) -> str:
    """
    Process markdown content and return HTML.

    Args:
        content: Raw markdown text

    Returns:
        Rendered HTML string
    """
    return markdown2.markdown(
        content,
        extras=['fenced-code-blocks', 'tables']
    )
```

### Bash

```bash
#!/bin/bash
# Script to run the markdown viewer

# Check Python version
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is required"
    exit 1
fi

# Run the application
python3 markdown_viewer.py
```

### SQL

```sql
-- Example database schema for storing markdown documents
CREATE TABLE documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_title ON documents(title);
```

## Conclusion

This technical guide demonstrates the comprehensive capabilities of the Offline Markdown Viewer for creating professional documentation.

---

**Version:** 1.0
**Last Updated:** 2025-11-09
**Author:** Offline Markdown Viewer Team
