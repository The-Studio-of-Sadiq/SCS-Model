"""Minimal WordprocessingML builders: paragraphs with inline maths, equations, tables, images."""
import re
from xml.sax.saxutils import escape

MF = '<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
CT = f'<m:ctrlPr>{MF}</m:ctrlPr>'


def _mr(t, plain=False):
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if plain else ''
    return f'<m:r>{sty}{MF}<m:t xml:space="preserve">{escape(t)}</m:t></m:r>'


class _P:
    def __init__(self, s): self.s, self.i = s, 0

    def group(self):
        if self.s[self.i] == '{':
            self.i += 1
            r = self.seq('}')
            self.i += 1
            return r
        return self.atom()

    def atom(self):
        s = self.s
        if s[self.i] == '\\':
            m = re.match(r'\\([A-Za-z]+)', s[self.i:])
            c = m.group(1)
            self.i += m.end()
            if c == 'frac':
                a, b = self.group(), self.group()
                return f'<m:f><m:fPr>{CT}</m:fPr><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'
            if c == 'bar':
                return f'<m:acc><m:accPr><m:chr m:val="\u0305"/>{CT}</m:accPr><m:e>{self.group()}</m:e></m:acc>'
            if c == 'D':
                return f'<m:d><m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/>{CT}</m:dPr><m:e>{self.group()}</m:e></m:d>'
            if c == 'p':
                j = s.index('}', self.i)
                t = s[self.i + 1:j]
                self.i = j + 1
                return _mr(t, True)
            if c == 'sum':
                lo = hi = ''
                while self.i < len(s) and s[self.i] in '_^':
                    k = s[self.i]
                    self.i += 1
                    if k == '_': lo = self.group()
                    else: hi = self.group()
                hide = '' if hi else '<m:supHide m:val="1"/>'
                e = self.seq('}', stop=';')
                if self.i < len(s) and s[self.i] == ';': self.i += 1
                return (f'<m:nary><m:naryPr><m:chr m:val="\u2211"/><m:limLoc m:val="undOvr"/>{hide}{CT}</m:naryPr>'
                        f'<m:sub>{lo}</m:sub><m:sup>{hi}</m:sup><m:e>{e}</m:e></m:nary>')
            raise ValueError(c)
        m = re.match(r'[A-Za-z\u0370-\u03ff]|[0-9.,]+|.', s[self.i:])
        self.i += m.end()
        return _mr(m.group(0))

    def seq(self, end=None, stop=None):
        out = []
        while self.i < len(self.s) and self.s[self.i] not in (end, stop):
            b = self.atom() if self.s[self.i] != '{' else self.group()
            sub = sup = None
            while self.i < len(self.s) and self.s[self.i] in '_^':
                k = self.s[self.i]
                self.i += 1
                if k == '_': sub = self.group()
                else: sup = self.group()
            if sub and sup:
                b = f'<m:sSubSup><m:sSubSupPr>{CT}</m:sSubSupPr><m:e>{b}</m:e><m:sub>{sub}</m:sub><m:sup>{sup}</m:sup></m:sSubSup>'
            elif sub:
                b = f'<m:sSub><m:sSubPr>{CT}</m:sSubPr><m:e>{b}</m:e><m:sub>{sub}</m:sub></m:sSub>'
            elif sup:
                b = f'<m:sSup><m:sSupPr>{CT}</m:sSupPr><m:e>{b}</m:e><m:sup>{sup}</m:sup></m:sSup>'
            out.append(b)
        return ''.join(out)


def omath(s): return f'<m:oMath>{_P(s).seq()}</m:oMath>'


def eq(src, num):
    return ('<w:p><w:pPr><w:tabs><w:tab w:val="center" w:pos="4513"/><w:tab w:val="right" w:pos="9026"/></w:tabs>'
            f'<w:spacing w:before="120" w:after="120"/></w:pPr><w:r><w:tab/></w:r>{omath(src)}'
            f'<w:r><w:tab/><w:t>({num})</w:t></w:r></w:p>')


def runs(s, sz=None, bold=False):
    """**bold**, *italic*, $maths$."""
    z = f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>' if sz else ''
    out = []
    for tok in re.split(r'(\*\*.+?\*\*|\*[^*]+?\*|\$[^$]+\$)', s):
        if not tok: continue
        if tok[0] == '$':
            out.append(omath(tok[1:-1]))
            continue
        b, i = bold, False
        if tok.startswith('**'): tok, b = tok[2:-2], True
        elif tok[0] == '*' and len(tok) > 2: tok, i = tok[1:-1], True
        pr = ('<w:b/><w:bCs/>' if b else '') + ('<w:i/><w:iCs/>' if i else '') + z
        out.append(f'<w:r><w:rPr>{pr}</w:rPr><w:t xml:space="preserve">{escape(tok)}</w:t></w:r>')
    return ''.join(out)


def p(s, kind='body'):
    ppr = {'body': '<w:jc w:val="both"/>',
           'item': '<w:ind w:left="720" w:hanging="360"/><w:jc w:val="both"/>',
           'ref': '<w:ind w:left="720" w:hanging="720"/>',
           'cap': '<w:keepNext/><w:spacing w:before="160"/>',
           'fig': '<w:jc w:val="center"/>', 'note': '<w:spacing w:before="60"/><w:jc w:val="both"/>',
           'h1': '<w:pStyle w:val="Heading1"/>', 'h2': '<w:pStyle w:val="Heading2"/>', 'h3': '<w:pStyle w:val="Heading3"/>',
           'title': '<w:pStyle w:val="Title"/>'}[kind]
    return f'<w:p><w:pPr>{ppr}</w:pPr>{runs(s, 20 if kind == "note" else None, kind == "cap")}</w:p>'


def table(rows, widths, sz=18, left=(0,)):
    tot = sum(widths)
    bd = ''.join(f'<w:{k} w:val="single" w:sz="6" w:space="0" w:color="000000"/>'
                 for k in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    out = [f'<w:tbl><w:tblPr><w:tblW w:w="{tot}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{bd}</w:tblBorders>'
           '<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="70" w:type="dxa"/>'
           '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>'
           + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>']
    for n, r in enumerate(rows):
        assert len(r) == len(widths), r
        out.append('<w:tr><w:trPr><w:cantSplit/>' + ('<w:tblHeader/>' if n == 0 else '') + '</w:trPr>')
        for k, (c, w) in enumerate(zip(r, widths)):
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="F3F3F3"/>' if n == 0 else ''
            jc = 'left' if k in left and n else 'center'
            out.append(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{shd}<w:vAlign w:val="center"/></w:tcPr>'
                       f'<w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="{jc}"/></w:pPr>'
                       f'{runs(str(c), sz, n == 0)}</w:p></w:tc>')
        out.append('</w:tr>')
    return ''.join(out) + '</w:tbl><w:p><w:pPr><w:spacing w:after="60"/></w:pPr></w:p>'


def image(rid, n, name, alt, w, h, width_in=6.2):
    cx = int(width_in * 914400)
    cy = int(cx * h / w)
    return ('<w:p><w:pPr><w:keepNext/><w:jc w:val="center"/></w:pPr><w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0">'
            f'<wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{100 + n}" name="{name}" descr="{escape(alt)}"/>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{n}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/>'
            '<a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/>'
            f'<a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>')
