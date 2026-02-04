---
name: pptx
description: Create, edit, and analyze PowerPoint presentations. Invoke when user wants to work with PPTX files, slides, or presentations.
---

# PowerPoint (PPTX) Automation

This skill allows you to create, modify, and analyze PowerPoint presentations (.pptx).

## Usage

### 1. Basic Operations (python-pptx)
Use `python-pptx` library for standard operations like creating slides, adding text, and inserting images.

**Install**:
```bash
pip install python-pptx
```

**Example**:
```python
from pptx import Presentation
prs = Presentation()
slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Hello World"
prs.save('test.pptx')
```

### 2. Advanced Editing (OOXML)
For low-level access (comments, speaker notes, animations), you need to unpack the presentation to XML, edit it, and pack it back.

**Unpack**:
```bash
python .trae/skills/pptx/ooxml/scripts/unpack.py <office_file> <output_dir>
```

**Pack**:
```bash
python .trae/skills/pptx/ooxml/scripts/pack.py <input_directory> <office_file>
```

### 3. Visuals
**Generate Thumbnails**:
```bash
python .trae/skills/pptx/scripts/thumbnail.py template.pptx
```

## Resources
- `ooxml/`: OOXML reference and scripts.
- `scripts/`: Helper scripts.
