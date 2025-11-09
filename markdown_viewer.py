#!/usr/bin/env python3
"""
Offline Markdown Viewer
A comprehensive markdown editor and viewer with theme support and syntax highlighting.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import markdown2
from pathlib import Path
import webbrowser
from html import escape


class MarkdownViewer(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Offline Markdown Viewer")
        self.geometry("1200x800")

        # Current file tracking
        self.current_file = None
        self.current_directory = os.path.expanduser("~")

        # Theme settings
        self.themes = {
            "Light": {
                "bg": "#ffffff",
                "fg": "#000000",
                "editor_bg": "#ffffff",
                "editor_fg": "#000000",
                "preview_bg": "#ffffff",
                "sidebar_bg": "#f0f0f0",
                "select_bg": "#0078d7",
                "select_fg": "#ffffff"
            },
            "Dark": {
                "bg": "#1e1e1e",
                "fg": "#d4d4d4",
                "editor_bg": "#1e1e1e",
                "editor_fg": "#d4d4d4",
                "preview_bg": "#252526",
                "sidebar_bg": "#2d2d30",
                "select_bg": "#094771",
                "select_fg": "#ffffff"
            },
            "Solarized": {
                "bg": "#fdf6e3",
                "fg": "#657b83",
                "editor_bg": "#fdf6e3",
                "editor_fg": "#657b83",
                "preview_bg": "#eee8d5",
                "sidebar_bg": "#eee8d5",
                "select_bg": "#268bd2",
                "select_fg": "#fdf6e3"
            }
        }
        self.current_theme = "Light"

        # Mode tracking (edit or preview)
        self.mode = tk.StringVar(value="edit")

        self.create_widgets()
        self.create_menu()
        self.apply_theme()

    def create_menu(self):
        """Create the menu bar"""
        menubar = tk.Menu(self)
        self.config(menu=menubar)

        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open File", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="Open Folder", command=self.open_folder, accelerator="Ctrl+Shift+O")
        file_menu.add_separator()
        file_menu.add_command(label="Save", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As", command=self.save_file_as, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.quit)

        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_radiobutton(label="Edit Mode", variable=self.mode,
                                   value="edit", command=self.switch_mode)
        view_menu.add_radiobutton(label="Preview Mode", variable=self.mode,
                                   value="preview", command=self.switch_mode)
        view_menu.add_separator()
        view_menu.add_command(label="Refresh Preview", command=self.update_preview, accelerator="F5")

        # Theme menu
        theme_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Theme", menu=theme_menu)
        for theme_name in self.themes.keys():
            theme_menu.add_command(label=theme_name,
                                  command=lambda t=theme_name: self.change_theme(t))

        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Markdown Guide", command=self.show_markdown_guide)

        # Keyboard bindings
        self.bind('<Control-o>', lambda e: self.open_file())
        self.bind('<Control-O>', lambda e: self.open_folder())
        self.bind('<Control-s>', lambda e: self.save_file())
        self.bind('<Control-S>', lambda e: self.save_file_as())
        self.bind('<F5>', lambda e: self.update_preview())

    def create_widgets(self):
        """Create all the UI widgets"""
        # Main container
        main_paned = ttk.PanedWindow(self, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True)

        # Left sidebar - File browser
        sidebar_frame = ttk.Frame(main_paned, width=250)
        main_paned.add(sidebar_frame, weight=0)

        # Sidebar header
        sidebar_header = ttk.Frame(sidebar_frame)
        sidebar_header.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(sidebar_header, text="Files", font=('Arial', 12, 'bold')).pack(side=tk.LEFT)
        ttk.Button(sidebar_header, text="Browse", command=self.open_folder, width=8).pack(side=tk.RIGHT)

        # File tree
        tree_frame = ttk.Frame(sidebar_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        tree_scroll = ttk.Scrollbar(tree_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.file_tree = ttk.Treeview(tree_frame, yscrollcommand=tree_scroll.set, show='tree')
        self.file_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.config(command=self.file_tree.yview)

        self.file_tree.bind('<<TreeviewSelect>>', self.on_file_select)

        # Right side - Editor and Preview
        content_frame = ttk.Frame(main_paned)
        main_paned.add(content_frame, weight=1)

        # Toolbar
        toolbar = ttk.Frame(content_frame)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        ttk.Label(toolbar, text="Mode:").pack(side=tk.LEFT, padx=5)
        ttk.Radiobutton(toolbar, text="Edit", variable=self.mode,
                       value="edit", command=self.switch_mode).pack(side=tk.LEFT)
        ttk.Radiobutton(toolbar, text="Preview", variable=self.mode,
                       value="preview", command=self.switch_mode).pack(side=tk.LEFT)

        ttk.Separator(toolbar, orient=tk.VERTICAL).pack(side=tk.LEFT, fill=tk.Y, padx=10)

        ttk.Button(toolbar, text="Refresh", command=self.update_preview).pack(side=tk.LEFT, padx=5)
        ttk.Button(toolbar, text="Export HTML", command=self.export_html).pack(side=tk.LEFT, padx=5)

        self.file_label = ttk.Label(toolbar, text="No file open", font=('Arial', 10, 'italic'))
        self.file_label.pack(side=tk.RIGHT, padx=10)

        # Editor (Text widget)
        self.editor_frame = ttk.Frame(content_frame)
        self.editor_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        editor_scroll = ttk.Scrollbar(self.editor_frame)
        editor_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.editor = scrolledtext.ScrolledText(
            self.editor_frame,
            wrap=tk.WORD,
            undo=True,
            font=('Consolas', 11),
            yscrollcommand=editor_scroll.set
        )
        self.editor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        editor_scroll.config(command=self.editor.yview)

        # Auto-update preview on text change
        self.editor.bind('<<Modified>>', self.on_text_modified)

        # Preview (HTML rendering using Text widget with rich text)
        self.preview_frame = ttk.Frame(content_frame)

        preview_scroll = ttk.Scrollbar(self.preview_frame)
        preview_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.preview = tk.Text(
            self.preview_frame,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=('Arial', 11),
            yscrollcommand=preview_scroll.set
        )
        self.preview.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        preview_scroll.config(command=self.preview.yview)

        # Status bar
        self.status_bar = ttk.Label(self, text="Ready", relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def populate_tree(self, directory):
        """Populate the file tree with markdown files from directory"""
        self.file_tree.delete(*self.file_tree.get_children())

        if not os.path.exists(directory):
            return

        self.current_directory = directory

        def insert_node(parent, path):
            """Recursively insert files and folders"""
            try:
                items = sorted(os.listdir(path))
            except PermissionError:
                return

            for item in items:
                item_path = os.path.join(path, item)

                if os.path.isdir(item_path):
                    # Add folder
                    node = self.file_tree.insert(parent, 'end', text=f"📁 {item}",
                                                 values=[item_path], open=False)
                    insert_node(node, item_path)
                elif item.endswith('.md'):
                    # Add markdown file
                    self.file_tree.insert(parent, 'end', text=f"📄 {item}",
                                         values=[item_path])

        insert_node('', directory)

    def on_file_select(self, event):
        """Handle file selection from tree"""
        selection = self.file_tree.selection()
        if not selection:
            return

        item = selection[0]
        values = self.file_tree.item(item, 'values')

        if values:
            file_path = values[0]
            if os.path.isfile(file_path) and file_path.endswith('.md'):
                self.load_file(file_path)

    def open_file(self):
        """Open a single markdown file"""
        file_path = filedialog.askopenfilename(
            title="Open Markdown File",
            filetypes=[("Markdown files", "*.md"), ("All files", "*.*")],
            initialdir=self.current_directory
        )

        if file_path:
            self.load_file(file_path)

    def open_folder(self):
        """Open a folder and populate the file browser"""
        folder_path = filedialog.askdirectory(
            title="Open Folder",
            initialdir=self.current_directory
        )

        if folder_path:
            self.populate_tree(folder_path)
            self.status_bar.config(text=f"Opened folder: {folder_path}")

    def load_file(self, file_path):
        """Load a markdown file into the editor"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            self.editor.delete('1.0', tk.END)
            self.editor.insert('1.0', content)

            self.current_file = file_path
            self.file_label.config(text=os.path.basename(file_path))
            self.status_bar.config(text=f"Loaded: {file_path}")

            # Update preview if in preview mode
            if self.mode.get() == "preview":
                self.update_preview()

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load file: {str(e)}")

    def save_file(self):
        """Save the current file"""
        if not self.current_file:
            self.save_file_as()
            return

        try:
            content = self.editor.get('1.0', tk.END)
            with open(self.current_file, 'w', encoding='utf-8') as f:
                f.write(content)

            self.status_bar.config(text=f"Saved: {self.current_file}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save file: {str(e)}")

    def save_file_as(self):
        """Save the current content to a new file"""
        file_path = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".md",
            filetypes=[("Markdown files", "*.md"), ("All files", "*.*")],
            initialdir=self.current_directory
        )

        if file_path:
            self.current_file = file_path
            self.save_file()
            self.file_label.config(text=os.path.basename(file_path))

    def switch_mode(self):
        """Switch between edit and preview modes"""
        if self.mode.get() == "edit":
            self.preview_frame.pack_forget()
            self.editor_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        else:
            self.editor_frame.pack_forget()
            self.preview_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            self.update_preview()

    def on_text_modified(self, event):
        """Handle text modification for auto-preview update"""
        # Reset the modified flag
        self.editor.edit_modified(False)

        # Auto-update preview if in preview mode
        if self.mode.get() == "preview":
            # Debounce updates - only update after 500ms of no typing
            if hasattr(self, '_update_timer'):
                self.after_cancel(self._update_timer)
            self._update_timer = self.after(500, self.update_preview)

    def update_preview(self):
        """Update the preview with rendered HTML"""
        content = self.editor.get('1.0', tk.END)

        try:
            # Convert markdown to HTML with extras
            html = markdown2.markdown(
                content,
                extras=[
                    "fenced-code-blocks",
                    "tables",
                    "break-on-newline",
                    "code-friendly",
                    "cuddled-lists",
                    "header-ids",
                    "highlightjs-lang",
                    "html-classes",
                    "markdown-in-html",
                    "metadata",
                    "nofollow",
                    "numbering",
                    "pyshell",
                    "smarty-pants",
                    "spoiler",
                    "strike",
                    "tag-friendly",
                    "task_list",
                    "wiki-tables"
                ]
            )

            # Render in preview
            self.render_html_in_text(html)

        except Exception as e:
            messagebox.showerror("Preview Error", f"Failed to render preview: {str(e)}")

    def render_html_in_text(self, html):
        """Render HTML content in the Text widget (simplified rendering)"""
        self.preview.config(state=tk.NORMAL)
        self.preview.delete('1.0', tk.END)

        # Simple HTML to text conversion for preview
        # This is a simplified version - for full HTML rendering, consider using tkinterweb
        import re

        # Remove HTML tags but preserve structure
        text = html

        # Replace headers
        text = re.sub(r'<h1>(.*?)</h1>', r'\n\n━━━ \1 ━━━\n', text, flags=re.DOTALL)
        text = re.sub(r'<h2>(.*?)</h2>', r'\n\n▬▬ \1 ▬▬\n', text, flags=re.DOTALL)
        text = re.sub(r'<h3>(.*?)</h3>', r'\n\n── \1 ──\n', text, flags=re.DOTALL)
        text = re.sub(r'<h[4-6]>(.*?)</h[4-6]>', r'\n\n• \1\n', text, flags=re.DOTALL)

        # Replace code blocks
        text = re.sub(r'<pre><code[^>]*>(.*?)</code></pre>', r'\n┌─────────────\n│ \1\n└─────────────\n', text, flags=re.DOTALL)
        text = re.sub(r'<code>(.*?)</code>', r'`\1`', text, flags=re.DOTALL)

        # Replace lists
        text = re.sub(r'<li>(.*?)</li>', r'  • \1\n', text, flags=re.DOTALL)
        text = re.sub(r'<ul>', r'\n', text)
        text = re.sub(r'</ul>', r'\n', text)
        text = re.sub(r'<ol>', r'\n', text)
        text = re.sub(r'</ol>', r'\n', text)

        # Replace paragraphs
        text = re.sub(r'<p>(.*?)</p>', r'\1\n\n', text, flags=re.DOTALL)

        # Replace links
        text = re.sub(r'<a[^>]*href="([^"]*)"[^>]*>(.*?)</a>', r'\2 (\1)', text, flags=re.DOTALL)

        # Replace emphasis
        text = re.sub(r'<strong>(.*?)</strong>', r'**\1**', text, flags=re.DOTALL)
        text = re.sub(r'<em>(.*?)</em>', r'*\1*', text, flags=re.DOTALL)

        # Replace tables
        text = re.sub(r'<table[^>]*>', r'\n┌─────────────┐\n', text)
        text = re.sub(r'</table>', r'└─────────────┘\n', text)
        text = re.sub(r'<tr[^>]*>', r'│ ', text)
        text = re.sub(r'</tr>', r' │\n', text)
        text = re.sub(r'<t[hd][^>]*>', r'', text)
        text = re.sub(r'</t[hd]>', r' | ', text)

        # Remove remaining HTML tags
        text = re.sub(r'<[^>]+>', '', text)

        # Unescape HTML entities
        text = text.replace('&lt;', '<')
        text = text.replace('&gt;', '>')
        text = text.replace('&amp;', '&')
        text = text.replace('&quot;', '"')

        self.preview.insert('1.0', text)
        self.preview.config(state=tk.DISABLED)

    def export_html(self):
        """Export the current markdown as an HTML file"""
        if not self.current_file:
            messagebox.showwarning("No File", "Please open a file first")
            return

        file_path = filedialog.asksaveasfilename(
            title="Export HTML",
            defaultextension=".html",
            filetypes=[("HTML files", "*.html"), ("All files", "*.*")],
            initialfile=os.path.splitext(os.path.basename(self.current_file))[0] + ".html"
        )

        if file_path:
            try:
                content = self.editor.get('1.0', tk.END)
                html = markdown2.markdown(
                    content,
                    extras=[
                        "fenced-code-blocks",
                        "tables",
                        "break-on-newline",
                        "code-friendly",
                        "cuddled-lists",
                        "header-ids"
                    ]
                )

                # Create a full HTML document with styling
                full_html = self.create_full_html(html)

                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(full_html)

                self.status_bar.config(text=f"Exported: {file_path}")
                messagebox.showinfo("Success", f"HTML exported to:\n{file_path}")

            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to export HTML: {str(e)}")

    def create_full_html(self, body_html):
        """Create a complete HTML document with styling"""
        theme_colors = self.themes[self.current_theme]

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{os.path.basename(self.current_file) if self.current_file else 'Markdown Preview'}</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/styles/github-dark.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.8.0/highlight.min.js"></script>
    <script>hljs.highlightAll();</script>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background-color: {theme_colors['bg']};
            color: {theme_colors['fg']};
        }}

        code {{
            background-color: rgba(128, 128, 128, 0.1);
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', Courier, monospace;
        }}

        pre {{
            background-color: #1e1e1e;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}

        pre code {{
            background-color: transparent;
            padding: 0;
        }}

        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }}

        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}

        th {{
            background-color: rgba(128, 128, 128, 0.2);
            font-weight: bold;
        }}

        blockquote {{
            border-left: 4px solid #0078d7;
            margin: 20px 0;
            padding-left: 20px;
            color: #666;
        }}

        img {{
            max-width: 100%;
            height: auto;
        }}

        h1, h2, h3, h4, h5, h6 {{
            margin-top: 24px;
            margin-bottom: 16px;
        }}

        h1 {{
            border-bottom: 2px solid #eee;
            padding-bottom: 10px;
        }}

        h2 {{
            border-bottom: 1px solid #eee;
            padding-bottom: 8px;
        }}

        a {{
            color: #0078d7;
            text-decoration: none;
        }}

        a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
{body_html}
</body>
</html>"""

    def change_theme(self, theme_name):
        """Change the application theme"""
        self.current_theme = theme_name
        self.apply_theme()
        self.status_bar.config(text=f"Theme changed to: {theme_name}")

    def apply_theme(self):
        """Apply the current theme to all widgets"""
        theme = self.themes[self.current_theme]

        # Apply to editor
        self.editor.config(
            bg=theme['editor_bg'],
            fg=theme['editor_fg'],
            insertbackground=theme['editor_fg'],
            selectbackground=theme['select_bg'],
            selectforeground=theme['select_fg']
        )

        # Apply to preview
        self.preview.config(
            bg=theme['preview_bg'],
            fg=theme['fg'],
            selectbackground=theme['select_bg'],
            selectforeground=theme['select_fg']
        )

    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "About",
            "Offline Markdown Viewer\n\n"
            "A comprehensive markdown editor and viewer\n"
            "with theme support and syntax highlighting.\n\n"
            "Features:\n"
            "• Edit and preview markdown files\n"
            "• File browser for quick navigation\n"
            "• Theme customization\n"
            "• Syntax highlighting\n"
            "• HTML export\n\n"
            "Built with Python, tkinter, and markdown2"
        )

    def show_markdown_guide(self):
        """Show a markdown syntax guide"""
        guide = """# Markdown Guide

## Headers
# H1
## H2
### H3

## Emphasis
*italic* or _italic_
**bold** or __bold__
***bold italic***

## Lists
- Unordered item 1
- Unordered item 2

1. Ordered item 1
2. Ordered item 2

## Links
[Link text](https://example.com)

## Images
![Alt text](image.png)

## Code
Inline `code` with backticks

```python
# Code block
def hello():
    print("Hello, World!")
```

## Tables
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |

## Blockquotes
> This is a quote

## Horizontal Rule
---
"""

        # Create a new window with the guide
        guide_window = tk.Toplevel(self)
        guide_window.title("Markdown Guide")
        guide_window.geometry("600x700")

        text = scrolledtext.ScrolledText(guide_window, wrap=tk.WORD, font=('Consolas', 10))
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        text.insert('1.0', guide)
        text.config(state=tk.DISABLED)


def main():
    app = MarkdownViewer()
    app.mainloop()


if __name__ == "__main__":
    main()
