import re
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

SRC = 'docs/SCRIPT_TRINH_BAY.md'
OUT = 'docs/SCRIPT_TRINH_BAY.docx'

doc = Document()

# Base style
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(11)

def add_runs(paragraph, text):
    # handle **bold** and `code`
    parts = re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', text)
    for part in parts:
        if not part:
            continue
        if part.startswith('**') and part.endswith('**'):
            run = paragraph.add_run(part[2:-2])
            run.bold = True
        elif part.startswith('`') and part.endswith('`'):
            run = paragraph.add_run(part[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(10)
            run.font.color.rgb = RGBColor(0x1F, 0x3B, 0x73)
        else:
            paragraph.add_run(part)

with open(SRC, encoding='utf-8') as f:
    lines = f.read().splitlines()

i = 0
n = len(lines)
while i < n:
    line = lines[i]
    stripped = line.strip()

    if stripped == '':
        i += 1
        continue

    if stripped == '---':
        # horizontal rule -> empty paragraph with bottom border-ish (just spacer)
        doc.add_paragraph('')
        i += 1
        continue

    if stripped.startswith('# '):
        p = doc.add_heading(stripped[2:], level=1)
        i += 1
        continue
    if stripped.startswith('## '):
        p = doc.add_heading(stripped[3:], level=2)
        i += 1
        continue
    if stripped.startswith('### '):
        p = doc.add_heading(stripped[4:], level=3)
        i += 1
        continue

    if stripped.startswith('> '):
        # blockquote -> italic gray paragraph
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Pt(18)
        run = p.add_run(stripped[2:])
        run.italic = True
        run.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
        add_runs(p, '')  # no-op placeholder
        # Actually we added run already; remove duplicate by re-building properly:
        # Rebuild: clear and add with formatting
        p.text = ''
        add_runs(p, stripped[2:])
        # make italic
        for r in p.runs:
            r.italic = True
            r.font.color.rgb = RGBColor(0x59, 0x59, 0x59)
        i += 1
        continue

    if stripped.startswith('- '):
        p = doc.add_paragraph(style='List Bullet')
        add_runs(p, stripped[2:])
        i += 1
        continue

    # normal paragraph (may span multiple lines until blank)
    para_lines = [stripped]
    i += 1
    while i < n and lines[i].strip() != '' and not lines[i].strip().startswith(('#', '##', '###', '>', '-', '---')):
        para_lines.append(lines[i].strip())
        i += 1
    p = doc.add_paragraph()
    add_runs(p, ' '.join(para_lines))

doc.save(OUT)
print('Saved', OUT)
