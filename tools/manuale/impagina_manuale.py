#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Impagina il manuale delle istruzioni operative a partire dal sorgente Markdown.

Uso:
    python3 impagina_manuale.py SORGENTE.md CARTELLA_DI_USCITA [--nome RADICE]

Produce RADICE.docx e RADICE.pdf. Il sorgente Markdown resta la fonte di verità:
lo strumento non modifica il testo, toglie soltanto la sezione «Indice» scritta a
mano (sostituita dal sommario con i numeri di pagina) e le righe di separazione.

Occorrono: pandoc, LibreOffice (comando soffice) e il pacchetto Python python-docx.
Il secondo passo (sommario e PDF) è svolto da aggiorna_sommario_pdf.py, che deve
essere eseguito da un interprete Python che abbia il modulo «uno» di LibreOffice.
"""
import argparse, os, re, shutil, subprocess, sys, tempfile, hashlib

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

QUI = os.path.dirname(os.path.abspath(__file__))
SERIF, SANS, MONO = 'Cambria', 'Calibri', 'Consolas'
BLU = RGBColor(0x1F, 0x3A, 0x5F)
GRIGIO = RGBColor(0x55, 0x55, 0x55)
LARGHEZZA_UTILE_CM = 16.0


def trova(comandi):
    for c in comandi:
        p = shutil.which(c)
        if p:
            return p
    for p in (r'C:\Program Files\LibreOffice\program\soffice.exe',
              r'C:\Program Files (x86)\LibreOffice\program\soffice.exe',
              '/Applications/LibreOffice.app/Contents/MacOS/soffice'):
        if os.path.basename(p).split('.')[0] in [os.path.basename(c).split('.')[0] for c in comandi] and os.path.exists(p):
            return p
    sys.exit('Comando non trovato: ' + ' oppure '.join(comandi))


def leggi_sorgente(percorso):
    """Restituisce (titolo, sottotitolo, campi dell'intestazione, corpo Markdown)."""
    t = open(percorso, 'rb').read().decode('utf-8').replace('\r\n', '\n')
    righe = t.split('\n')
    if not righe[0].startswith('# '):
        sys.exit('La prima riga del sorgente deve essere il titolo di primo livello.')
    titolo = righe[0][2:].strip()
    i = 1
    blocchi = []
    while i < len(righe) and not righe[i].startswith('#'):
        if righe[i].strip():
            blocchi.append(righe[i].strip())
        i += 1
    intest = next((b for b in blocchi if b.startswith('Titolo:')), None)
    if intest is None:
        sys.exit('Intestazione «Titolo: … Classificazione: …» non trovata.')
    sottotitolo = next((b for b in blocchi if b is not intest), '')
    campi = []
    for nome in ('Versione', 'Data', 'Autori', 'Hash', 'Classificazione'):
        m = re.search(nome + r': (.*?)(?= (?:Versione|Data|Autori|Hash|Classificazione): |$)', intest)
        if m:
            campi.append((nome, m.group(1).strip().rstrip('.')))
    corpo = '\n'.join(righe[i:])
    # la sezione «Indice» scritta a mano è sostituita dal sommario generato
    corpo, n = re.subn(r'\n## Indice\n.*?(?=\n#{1,2} )', '\n', corpo, count=1, flags=re.S)
    corpo = re.sub(r'\n---\n', '\n', corpo)
    return titolo, sottotitolo, campi, corpo, bool(n)


def font(stile, nome, pt=None, grassetto=None, colore=None, corsivo=None):
    f = stile.font
    f.name = nome
    rpr = stile.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in list(rf.attrib):
        del rf.attrib[a]
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(a), nome)
    if pt is not None: f.size = Pt(pt)
    if grassetto is not None: f.bold = grassetto
    if corsivo is not None: f.italic = corsivo
    if colore is not None: f.color.rgb = colore


def campo(paragrafo, istruzione):
    """Inserisce un campo di Word (per esempio PAGE) nel paragrafo."""
    for tipo, testo in (('begin', None), (None, istruzione), ('end', None)):
        r = paragrafo.add_run()
        if tipo:
            c = OxmlElement('w:fldChar'); c.set(qn('w:fldCharType'), tipo); r._r.append(c)
        else:
            it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = testo; r._r.append(it)
    return paragrafo


def bordo_sotto(paragrafo, colore='1F3A5F', spessore=6):
    ppr = paragrafo._p.get_or_add_pPr()
    b = OxmlElement('w:pBdr'); s = OxmlElement('w:bottom')
    for k, v in (('w:val', 'single'), ('w:sz', str(spessore)), ('w:space', '4'), ('w:color', colore)):
        s.set(qn(k), v)
    b.append(s); ppr.append(b)


def crea_modello(pandoc, percorso, titolo_corto, piede):
    """Modello di stili per pandoc: formato A4, caratteri, titoli, testatina e piè di pagina."""
    subprocess.run([pandoc, '-o', percorso, '--print-default-data-file', 'reference.docx'], check=True)
    d = Document(percorso)
    s = d.sections[0]
    s.orientation = WD_ORIENT.PORTRAIT
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.5)
    s.top_margin, s.bottom_margin = Cm(2.6), Cm(2.4)
    s.header_distance, s.footer_distance = Cm(1.2), Cm(1.1)
    s.different_first_page_header_footer = True
    class Stili(dict):
        # ricerca per nome senza distinguere maiuscole: pandoc scrive «Heading 1», Word «heading 1»
        def __missing__(self, k):
            if k.lower() in self:
                return self[k.lower()]
            nuovo = d.styles.add_style(k, 1)  # stile di paragrafo assente nel modello: lo crea
            nuovo.base_style = self['normal']
            self[k.lower()] = nuovo
            return nuovo
    st = Stili((x.name.lower(), x) for x in d.styles)
    font(st['Normal'], SERIF, 10.5)
    for nome in ('Body Text', 'First Paragraph', 'Compact'):
        font(st[nome], SERIF, 10.5)
        pf = st[nome].paragraph_format
        pf.space_before, pf.space_after = Pt(0), Pt(6 if nome != 'Compact' else 2)
        pf.line_spacing = 1.18
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if nome != 'Compact' else WD_ALIGN_PARAGRAPH.LEFT
        pf.widow_control = True
    font(st['Title'], SANS, 26, True, BLU)
    st['Title'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    st['Title'].paragraph_format.space_before = Pt(150)
    st['Title'].paragraph_format.space_after = Pt(10)
    font(st['Subtitle'], SANS, 14, False, GRIGIO)
    st['Subtitle'].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    st['Subtitle'].paragraph_format.space_after = Pt(30)
    font(st['Heading 1'], SANS, 20, True, BLU)
    h1 = st['Heading 1'].paragraph_format
    h1.page_break_before, h1.space_before, h1.space_after, h1.keep_with_next = True, Pt(0), Pt(18), True
    font(st['Heading 2'], SANS, 14, True, BLU)
    h2 = st['Heading 2'].paragraph_format
    h2.space_before, h2.space_after, h2.keep_with_next = Pt(18), Pt(6), True
    font(st['Heading 3'], SANS, 11.5, True, BLU)
    font(st['TOC Heading'], SANS, 20, True, BLU)
    st['TOC Heading'].paragraph_format.page_break_before = True
    st['TOC Heading'].paragraph_format.space_after = Pt(14)
    font(st['Verbatim Char'], MONO, 9.5)
    font(st['Header'], SANS, 8.5, colore=GRIGIO)
    font(st['Footer'], SANS, 8.5, colore=GRIGIO)
    # testatina e piè di pagina (assenti nella prima pagina)
    p = s.header.paragraphs[0]; p.text = titolo_corto; p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.style = st['Header']
    bordo_sotto(p, 'AAAAAA', 4)
    p = s.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.style = st['Footer']
    p.add_run(piede + '\t\tPagina ')
    campo(p, 'PAGE')
    p.add_run(' di ')
    campo(p, 'NUMPAGES')
    ppr = p._p.get_or_add_pPr(); tabs = OxmlElement('w:tabs')
    for val, pos in (('center', 4536), ('right', 9072)):
        tb = OxmlElement('w:tab'); tb.set(qn('w:val'), val); tb.set(qn('w:pos'), str(pos)); tabs.append(tb)
    ppr.append(tabs)
    s.first_page_header.paragraphs[0].text = ''
    s.first_page_footer.paragraphs[0].text = ''
    d.save(percorso)


def sfondo(cella, colore):
    tcpr = cella._tc.get_or_add_tcPr()
    sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), colore)
    tcpr.append(sh)


def sistema_tabelle(d):
    for t in d.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblpr = t._tbl.tblPr
        for vecchio in tblpr.findall(qn('w:tblBorders')):
            tblpr.remove(vecchio)
        b = OxmlElement('w:tblBorders')
        for lato in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            e = OxmlElement('w:' + lato)
            for k, v in (('w:val', 'single'), ('w:sz', '4'), ('w:space', '0'), ('w:color', 'B5B5B5')):
                e.set(qn(k), v)
            b.append(e)
        tblpr.append(b)
        lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblpr.append(lay)
        # larghezze proporzionali alla lunghezza del contenuto, entro un minimo e un massimo
        ncol = len(t.columns)
        minimi, pesi = [], []
        for j in range(ncol):
            testi = [r.cells[j].text for r in t.rows if j < len(r.cells)]
            parola = max((len(w) for x in testi for w in x.split()), default=1)
            minimi.append(min(parola * 0.19 + 0.55, LARGHEZZA_UTILE_CM / ncol))  # la parola più lunga non si spezza
            pesi.append(min(max(len(x) for x in testi), 70))
        resto = max(LARGHEZZA_UTILE_CM - sum(minimi), 0)
        extra = [max(p - m / 0.19, 0) for p, m in zip(pesi, minimi)]
        tot = sum(extra) or 1
        larg = [m + resto * e / tot for m, e in zip(minimi, extra)]
        griglia = t._tbl.tblGrid
        for j, gc in enumerate(griglia.findall(qn('w:gridCol'))):
            gc.set(qn('w:w'), str(int(larg[j] * 567)))
        for i, r in enumerate(t.rows):
            trpr = r._tr.get_or_add_trPr()
            cs = OxmlElement('w:cantSplit'); trpr.append(cs)
            if i == 0:
                th = OxmlElement('w:tblHeader'); trpr.append(th)
            for j, c in enumerate(r.cells):
                c.width = Cm(larg[j])
                if i == 0:
                    sfondo(c, 'E4EAF2')
                for p in c.paragraphs:
                    p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.space_after = Pt(2)
                    p.paragraph_format.space_before = Pt(2)
                    for run in p.runs:
                        if run.font.size is None:
                            run.font.size = Pt(9)
                        if i == 0:
                            run.font.bold = True
                            run.font.name = SANS


def spazio_dopo_tabelle(d):
    """Il paragrafo che segue una tabella riceve uno spazio prima, per staccarlo."""
    from docx.text.paragraph import Paragraph
    for t in d.tables:
        succ = t._tbl.getnext()
        if succ is not None and succ.tag == qn('w:p'):
            Paragraph(succ, t._parent).paragraph_format.space_before = Pt(10)


def stacca_premessa(d):
    """La prima sezione dopo il sommario comincia su una pagina nuova."""
    for p in d.paragraphs:
        if p.style.name.lower() == 'heading 2':
            p.paragraph_format.page_break_before = True
            return


def frontespizio(d, campi):
    """Aggiunge sotto il sottotitolo i dati dell'intestazione del documento."""
    sub = next((p for p in d.paragraphs if p.style.name == 'Subtitle'), None)
    if sub is None:
        sys.exit('Sottotitolo non trovato nel documento generato.')
    bordo_sotto(sub)
    ancora = sub
    for nome, valore in campi:
        p = OxmlElement('w:p'); ancora._p.addnext(p)
        from docx.text.paragraph import Paragraph
        par = Paragraph(p, ancora._parent)
        par.style = next(x for x in d.styles if x.name.lower() == 'compact')
        r1 = par.add_run(nome + ': '); r1.font.name = SANS; r1.font.size = Pt(10.5); r1.font.bold = True; r1.font.color.rgb = GRIGIO
        r2 = par.add_run(valore); r2.font.name = SANS; r2.font.size = Pt(10.5)
        par.paragraph_format.space_after = Pt(4)
        ancora = par


def main():
    ap = argparse.ArgumentParser(description='Impagina il manuale in DOCX e PDF a partire dal Markdown.')
    ap.add_argument('sorgente'); ap.add_argument('uscita'); ap.add_argument('--nome', default=None)
    a = ap.parse_args()
    pandoc = trova(['pandoc'])
    soffice = trova(['soffice', 'libreoffice'])
    radice = a.nome or os.path.splitext(os.path.basename(a.sorgente))[0]
    os.makedirs(a.uscita, exist_ok=True)
    titolo, sottotitolo, campi, corpo, tolto = leggi_sorgente(a.sorgente)
    versione = dict(campi).get('Versione', '')
    classe = dict(campi).get('Classificazione', '')
    impronta = hashlib.sha256(open(a.sorgente, 'rb').read()).hexdigest()
    campi = [(n, v) for n, v in campi if n != 'Hash'] + [('Sorgente', os.path.basename(a.sorgente)), ('SHA-256 del sorgente', impronta)]
    with tempfile.TemporaryDirectory() as tmp:
        md = os.path.join(tmp, 'corpo.md'); open(md, 'w', encoding='utf-8').write(corpo)
        modello = os.path.join(tmp, 'modello.docx')
        crea_modello(pandoc, modello, 'Istruzioni operative v.%s — Manuale' % versione, classe)
        grezzo = os.path.join(tmp, 'grezzo.docx')
        subprocess.run([pandoc, md, '-f', 'markdown-yaml_metadata_block+pipe_tables', '-t', 'docx', '-o', grezzo,
                        '--reference-doc', modello, '--toc', '--toc-depth=2',
                        '-M', 'title=' + titolo, '-M', 'subtitle=' + sottotitolo, '-M', 'lang=it-IT',
                        '-M', 'toc-title=Sommario'], check=True)
        d = Document(grezzo)
        frontespizio(d, campi)
        sistema_tabelle(d)
        spazio_dopo_tabelle(d)
        stacca_premessa(d)
        d.core_properties.title = titolo
        d.core_properties.subject = sottotitolo
        d.core_properties.author = dict(campi).get('Autori', '')
        d.core_properties.language = 'it-IT'
        intermedio = os.path.join(tmp, 'intermedio.docx'); d.save(intermedio)
        docx_out = os.path.abspath(os.path.join(a.uscita, radice + '.docx'))
        pdf_out = os.path.abspath(os.path.join(a.uscita, radice + '.pdf'))
        passo2 = os.path.join(QUI, 'aggiorna_sommario_pdf.py')
        interpreti = [sys.executable]
        base = os.path.dirname(os.path.realpath(soffice))
        interpreti += [os.path.join(base, n) for n in ('python.exe', 'python') if os.path.exists(os.path.join(base, n))]
        for interp in interpreti:
            r = subprocess.run([interp, passo2, soffice, intermedio, docx_out, pdf_out], capture_output=True, text=True)
            if r.returncode == 0:
                break
        else:
            sys.exit('Aggiornamento del sommario e PDF non riusciti:\n' + r.stdout + r.stderr)
    print('Sezione «Indice» del sorgente sostituita dal sommario:', 'sì' if tolto else 'non presente')
    for p in (docx_out, pdf_out):
        print('%s  %d byte  %s' % (hashlib.sha256(open(p, 'rb').read()).hexdigest(), os.path.getsize(p), p))


if __name__ == '__main__':
    main()
