"""Build the revised SCS manuscript from the equation-fixed base document. Usage: build_revision.py BASE.docx OUT.docx"""
import re, sys, zipfile
from pathlib import Path
from PIL import Image
from docx_kit import image, p
from content_a import A
from content_b import B, REFS_ADD

base, out = sys.argv[1:3]
here = Path(__file__).parent
z = zipfile.ZipFile(base)
files = {n: z.read(n) for n in z.namelist()}
x = files['word/document.xml'].decode('utf8')
start = x.index('<w:body>') + 8
end = x.rindex('<w:sectPr')
blocks = [m.group(0) for m in re.finditer(r'<w:tbl>.*?</w:tbl>|<w:p[ >].*?</w:p>', x[start:end], re.S)]
assert ''.join(blocks) == x[start:end], 'unparsed content between blocks'
assert not set(A) & set(B)

FIG = {1: ('fig1_task_space_yz', 'Tasks plotted by complexity and skill with the 2026 frontier'),
       2: ('fig2_frontier_sensitivity', 'Task index with sensitivity ranges and frontier offsets'),
       3: ('fig3_premium_and_waterfall', 'Cost premium components and changes in the frontier offset'),
       4: ('fig4_gender_sensitivity', 'Female share against task index with sensitivity ranges'),
       6: ('fig6_stage_blf_scatter', 'Stage index against published decline in workers per line')}
rels = files['word/_rels/document.xml.rels'].decode('utf8')


def fig(k):
    global rels
    name, alt = FIG[k]
    data = (here / 'out' / f'{name}.png').read_bytes()
    files[f'word/media/rev_{name}.png'] = data
    rels = rels.replace('</Relationships>', f'<Relationship Id="rIdRev{k}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/rev_{name}.png"/></Relationships>')
    w, h = Image.open(here / 'out' / f'{name}.png').size
    return image(f'rIdRev{k}', k, f'{name}.png', alt, w, h)


new = dict(A)
new[149] = 'FIG:1'
new.update({k: v for k, v in B.items() if v is not None})
res = []
for i, b in enumerate(blocks):
    if i in new:
        b = re.sub(r'FIG:(\d)', lambda m: fig(int(m.group(1))), new[i])
    res.append(b)


txt = lambda s: re.sub(r'<[^>]+>', '', s).replace('&amp;', '&')


def sub(i, a, c):
    assert a in res[i], (i, a)
    res[i] = res[i].replace(a, c)


res[24] = p(txt(res[24]).replace('Survey analyses (2005–2025) document', 'Survey analyses document')
            .replace('high-income OECD economies.', 'high-income OECD economies (World Bank Development Talk, 2026).'))
assert 'Talk' in res[24]
sub(31, 'Secondary calibration + probit', 'Secondary-data calibration')
sub(40, 'minimum human capital education', 'minimum education')
sub(136, 'IFC/ILO 2025', 'IFC &amp; ILO (2025)')

for a, c in (('MiB Working Paper', 'BRAC CED (2024)'), ('MiB Gender Paper', 'Matsuura &amp; Teng (2022)'), ('MiB 2025 Booklet', 'MiB (2025)'),
             ('BRAC / ETI / GIZ (2023)', 'ETI &amp; GIZ (2023)'), ('BRAC / ETI / GIZ', 'ETI &amp; GIZ (2023)'), ('MiB 2025<', 'MiB (2025)<')):
    sub(136, a, c)

# References: add new entries, drop entries no longer cited, sort.
refs = res[234:281]
body = txt(' '.join(res[:233] + res[282:]))
DROP = ('Bangladesh Garment Manufacturers', 'bdnews24', 'Business & Human', 'Centre for Policy Dialogue (CPD). (2024', 'GreenBlog',
        'LightCastle', 'The Business Standard (TBS). (2024, December 22', 'World Bank. (2022)', 'Bangladesh Energy Regulatory')
kept = [r for r in refs if not txt(r).startswith(DROP)]
print('dropped', len(refs) - len(kept), 'of', len(DROP))
kept += [p(v, 'ref') for v in REFS_ADD.values()]
kept = [r.replace('<w:ind w:left="0" w:firstLine="0"/>', '<w:ind w:left="720" w:hanging="720"/>') for r in kept if txt(r).strip()]
kept.sort(key=lambda r: txt(r).lower())
res[234:281] = [''.join(kept)]
for r in kept: print('  ', txt(r)[:75])

# Collapse runs of empty paragraphs left by deletions.
empty = lambda s: s.startswith('<w:p') and not txt(s).strip() and '<w:drawing' not in s and 'w:br' not in s and 'sectPr' not in s
final = []
for b in res:
    if b and empty(b): continue
    if b: final.append(b)
doc = x[:start] + ''.join(final) + x[end:]
used = set(re.findall(r'r:(?:embed|id)="([^"]+)"', doc))
for m in re.findall(r'<Relationship [^>]*?/>', rels):   # remove the superseded figures
    if '/image"' in m and re.search(r'Id="([^"]+)"', m).group(1) not in used:
        rels = rels.replace(m, '')
        files.pop('word/' + re.search(r'Target="([^"]+)"', m).group(1), None)
files['word/document.xml'] = doc.encode('utf8')
files['word/_rels/document.xml.rels'] = rels.encode('utf8')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
    for n, d in files.items(): o.writestr(n, d)
Path(here / 'out' / 'revised_text.txt').write_text('\n'.join(txt(re.sub(r'</w:p>', '\n', b)) for b in final), encoding='utf8')
