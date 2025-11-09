# Offline Markdown Viewer

A comprehensive offline Markdown rendering tool that converts `.md` files into readable, formatted HTML. Perfect for developers, writers, and researchers who prefer local documentation tools without online distractions.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## Features

- **Dual Mode Interface**: Switch seamlessly between edit and preview modes
- **File Browser**: Navigate through directories and quickly open markdown files
- **Markdown Support**: Full support for all Markdown elements including:
  - Headers (H1-H6)
  - Code blocks with syntax highlighting
  - Tables
  - Images
  - Lists (ordered and unordered)
  - Links
  - Blockquotes
  - Emphasis (bold, italic)
  - And more!
- **Theme Customization**: Choose from Light, Dark, and Solarized themes
- **HTML Export**: Export your markdown to standalone HTML files
- **Auto-save**: Save your work with keyboard shortcuts
- **Real-time Preview**: See changes as you type (with debouncing)
- **Syntax Highlighting**: Code blocks are beautifully highlighted
- **Markdown Guide**: Built-in syntax reference guide

## Screenshots

### Edit Mode
Edit your markdown files with a clean, distraction-free interface.

### Preview Mode
See your rendered markdown in real-time with proper formatting.

### File Browser
Navigate through your markdown files with an intuitive file tree.

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/Harshith073/offline-markdown-viewer.git
cd offline-markdown-viewer
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Starting the Application

Run the application using Python:

```bash
python markdown_viewer.py
```

Or make it executable and run directly:

```bash
chmod +x markdown_viewer.py
./markdown_viewer.py
```

### Basic Operations

#### Opening Files

**Open a Single File:**
- Menu: `File → Open File` (Ctrl+O)
- Click "Browse" in the sidebar and select a file

**Open a Folder:**
- Menu: `File → Open Folder` (Ctrl+Shift+O)
- The file tree will populate with all `.md` files in the directory

#### Editing

1. Switch to **Edit Mode** using the toolbar or `View → Edit Mode`
2. Type your markdown content
3. Save using `File → Save` (Ctrl+S)

#### Previewing

1. Switch to **Preview Mode** using the toolbar or `View → Preview Mode`
2. The preview updates automatically as you type
3. Press F5 to manually refresh the preview

#### Saving Files

- **Save**: `File → Save` or Ctrl+S
- **Save As**: `File → Save As` or Ctrl+Shift+S

#### Exporting to HTML

1. Open your markdown file
2. Click "Export HTML" in the toolbar or use `File → Export HTML`
3. Choose a location to save the HTML file
4. The exported file includes:
   - Full HTML document structure
   - Embedded CSS styling
   - Syntax highlighting (via CDN)
   - Your theme preferences

### Customization

#### Themes

Change themes via `Theme` menu:
- **Light**: Clean, bright interface for daytime use
- **Dark**: Easy on the eyes for nighttime coding
- **Solarized**: Popular color scheme for reduced eye strain

### Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+O | Open File |
| Ctrl+Shift+O | Open Folder |
| Ctrl+S | Save |
| Ctrl+Shift+S | Save As |
| F5 | Refresh Preview |

## Supported Markdown Features

### Headers
```markdown
# H1 Header
## H2 Header
### H3 Header
```

### Emphasis
```markdown
*italic* or _italic_
**bold** or __bold__
***bold italic***
~~strikethrough~~
```

### Lists
```markdown
- Unordered item
- Another item

1. Ordered item
2. Another item

- [ ] Task list item
- [x] Completed task
```

### Code

Inline code: `` `code` ``

Code blocks:
````markdown
```python
def hello():
    print("Hello, World!")
```
````

### Tables
```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
| Cell 3   | Cell 4   |
```

### Links and Images
```markdown
[Link text](https://example.com)
![Alt text](image.png)
```

### Blockquotes
```markdown
> This is a blockquote
> It can span multiple lines
```

### Horizontal Rules
```markdown
---
or
***
```

## File Structure

```
offline-markdown-viewer/
├── markdown_viewer.py      # Main application file
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── samples/               # Sample markdown files (optional)
    ├── example.md
    └── guide.md
```

## Dependencies

- **markdown2**: Comprehensive markdown parser with many extensions
- **pygments**: Syntax highlighting library

All dependencies are listed in `requirements.txt` and can be installed via pip.

## Technical Details

### Architecture

- **GUI Framework**: tkinter (Python's standard GUI library)
- **Markdown Parser**: markdown2 with extensive extras enabled
- **Syntax Highlighting**: Pygments for code highlighting

### Markdown Extras Enabled

The application uses markdown2 with the following extras for enhanced functionality:
- `fenced-code-blocks`: GitHub-style code blocks
- `tables`: Table support
- `break-on-newline`: Convert newlines to `<br>`
- `code-friendly`: Better code handling
- `cuddled-lists`: Improved list parsing
- `header-ids`: Auto-generate header IDs
- `task_list`: GitHub-style task lists
- And many more!

## Troubleshooting

### Application won't start
- Ensure Python 3.7+ is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`

### Preview not updating
- Press F5 to manually refresh
- Check that you're in Preview mode
- Ensure the markdown syntax is valid

### Images not showing in preview
- The simplified preview may not render images perfectly
- Use "Export HTML" to see full rendering with images

### Theme not applying
- Restart the application
- Check that the theme is selected in the Theme menu

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Future Enhancements

Potential features for future versions:
- [ ] Full HTML rendering in preview (using tkinterweb or webview)
- [ ] Plugin system for custom markdown extensions
- [ ] PDF export functionality
- [ ] Vim/Emacs keybindings
- [ ] Multi-file editing with tabs
- [ ] Search and replace functionality
- [ ] Spell checking
- [ ] Git integration
- [ ] Cloud sync support

## License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2025 Offline Markdown Viewer

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Acknowledgments

- Built with Python's tkinter library
- Markdown parsing by [markdown2](https://github.com/trentm/python-markdown2)
- Syntax highlighting by [Pygments](https://pygments.org/)

## Contact

For questions, issues, or suggestions, please open an issue on GitHub.

---

**Happy Markdown Editing!** 📝
