# Markdown Quick Reference

A quick guide to markdown syntax supported by the Offline Markdown Viewer.

## Headers

```markdown
# H1 Header
## H2 Header
### H3 Header
#### H4 Header
##### H5 Header
###### H6 Header
```

## Text Formatting

| Syntax | Result |
|--------|--------|
| `*italic*` or `_italic_` | *italic* |
| `**bold**` or `__bold__` | **bold** |
| `***bold italic***` | ***bold italic*** |
| `~~strikethrough~~` | ~~strikethrough~~ |

## Lists

### Unordered

```markdown
- Item 1
- Item 2
  - Nested item
  - Another nested item
- Item 3
```

Result:
- Item 1
- Item 2
  - Nested item
  - Another nested item
- Item 3

### Ordered

```markdown
1. First
2. Second
3. Third
```

Result:
1. First
2. Second
3. Third

### Task Lists

```markdown
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task
```

Result:
- [x] Completed task
- [ ] Incomplete task
- [ ] Another task

## Links

```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Title text")
```

Result:
[Link text](https://example.com)

## Images

```markdown
![Alt text](image.png)
![Alt text](image.png "Image title")
```

## Code

### Inline Code

```markdown
Use `backticks` for inline code.
```

Result: Use `backticks` for inline code.

### Code Blocks

````markdown
```python
def hello():
    print("Hello, World!")
```
````

Result:
```python
def hello():
    print("Hello, World!")
```

### Supported Languages

- Python
- JavaScript
- Java
- C/C++
- HTML/CSS
- SQL
- Bash
- And many more!

## Tables

```markdown
| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Cell 1   | Cell 2   | Cell 3   |
| Cell 4   | Cell 5   | Cell 6   |
```

Result:

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Cell 1   | Cell 2   | Cell 3   |
| Cell 4   | Cell 5   | Cell 6   |

### Alignment

```markdown
| Left | Center | Right |
|:-----|:------:|------:|
| L1   | C1     | R1    |
| L2   | C2     | R2    |
```

Result:

| Left | Center | Right |
|:-----|:------:|------:|
| L1   | C1     | R1    |
| L2   | C2     | R2    |

## Blockquotes

```markdown
> This is a blockquote
> It can span multiple lines
>
> > Nested blockquote
```

Result:

> This is a blockquote
> It can span multiple lines
>
> > Nested blockquote

## Horizontal Rules

```markdown
---
or
***
or
___
```

Result:

---

## Escaping Characters

Use backslash to escape special characters:

```markdown
\* Not italic \*
\** Not bold \**
\# Not a header
```

## HTML in Markdown

You can use HTML tags:

```markdown
<strong>Bold text</strong>
<em>Italic text</em>
<code>Code</code>
```

## Advanced Features

### Footnotes

```markdown
Here's a sentence with a footnote[^1].

[^1]: This is the footnote.
```

### Definition Lists

```markdown
Term 1
: Definition 1

Term 2
: Definition 2a
: Definition 2b
```

### Abbreviations

```markdown
*[HTML]: Hyper Text Markup Language
*[W3C]: World Wide Web Consortium

The HTML specification is maintained by the W3C.
```

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Ctrl+O | Open File |
| Ctrl+S | Save File |
| Ctrl+Shift+S | Save As |
| F5 | Refresh Preview |

## Tips and Tricks

### Tip 1: Use Preview Mode
Switch to preview mode (View → Preview Mode) to see how your markdown will look.

### Tip 2: Keyboard Shortcuts
Learn the keyboard shortcuts to work faster.

### Tip 3: Themes
Try different themes to reduce eye strain during long editing sessions.

### Tip 4: File Browser
Use the file browser to quickly navigate between multiple markdown files.

### Tip 5: Export HTML
Export to HTML to share your documents with others who don't have markdown viewers.

## Common Patterns

### Documentation Header

```markdown
# Project Name

**Version:** 1.0.0
**Author:** Your Name
**Date:** 2025-11-09

## Overview

Brief description of the project...
```

### Code Documentation

```markdown
## Function: `calculate_sum`

**Purpose:** Calculates the sum of two numbers

**Parameters:**
- `a` (int): First number
- `b` (int): Second number

**Returns:** int - Sum of a and b

**Example:**
```python
result = calculate_sum(5, 3)
print(result)  # Output: 8
```
````

### Meeting Notes

```markdown
# Meeting Notes - YYYY-MM-DD

## Attendees
- Person 1
- Person 2
- Person 3

## Agenda
1. Topic 1
2. Topic 2
3. Topic 3

## Discussion Points
- Point 1
- Point 2

## Action Items
- [ ] Task 1 - @Person1
- [ ] Task 2 - @Person2

## Next Meeting
**Date:** Next week
```

### Changelog

```markdown
# Changelog

## [1.0.0] - 2025-11-09

### Added
- New feature 1
- New feature 2

### Changed
- Updated feature 3

### Fixed
- Bug fix 1
- Bug fix 2
```

## Resources

- [Markdown Guide](https://www.markdownguide.org/)
- [CommonMark Spec](https://commonmark.org/)
- [GitHub Flavored Markdown](https://github.github.com/gfm/)

---

**Happy Writing!** 📝

*This reference guide is optimized for the Offline Markdown Viewer*
