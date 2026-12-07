#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Secondo passo dell'impaginazione: apre il DOCX con LibreOffice, aggiorna il
sommario (numeri di pagina), salva il DOCX definitivo ed esporta il PDF.

Uso: python aggiorna_sommario_pdf.py SOFFICE INGRESSO.docx USCITA.docx USCITA.pdf
Va eseguito da un interprete che abbia il modulo «uno» (su Windows: il python.exe
della cartella program di LibreOffice).
"""
import os, subprocess, sys, tempfile, time
import uno
from com.sun.star.beans import PropertyValue


def pv(nome, valore):
    p = PropertyValue(); p.Name = nome; p.Value = valore; return p


def main():
    soffice, ingresso, docx_out, pdf_out = sys.argv[1:5]
    profilo = tempfile.mkdtemp(prefix='lo-profilo-')
    pipe = 'impagina%d' % os.getpid()
    proc = subprocess.Popen([soffice, '--headless', '--norestore', '--nologo', '--nodefault',
                             '-env:UserInstallation=' + uno.systemPathToFileUrl(profilo),
                             '--accept=pipe,name=%s;urp;' % pipe],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        locale = uno.getComponentContext()
        risolutore = locale.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', locale)
        ctx = None
        for _ in range(120):
            try:
                ctx = risolutore.resolve('uno:pipe,name=%s;urp;StarOffice.ComponentContext' % pipe); break
            except Exception:
                time.sleep(0.5)
        if ctx is None:
            sys.exit('LibreOffice non risponde.')
        desktop = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
        doc = desktop.loadComponentFromURL(uno.systemPathToFileUrl(os.path.abspath(ingresso)), '_blank', 0, (pv('Hidden', True),))
        for _ in range(2):  # due passate: i numeri di pagina possono spostarsi dopo la prima
            indici = doc.getDocumentIndexes()
            for i in range(indici.getCount()):
                indici.getByIndex(i).update()
            doc.refresh()
        doc.storeToURL(uno.systemPathToFileUrl(docx_out), (pv('FilterName', 'MS Word 2007 XML'),))
        opzioni = uno.Any('[]com.sun.star.beans.PropertyValue', (
            pv('UseTaggedPDF', True), pv('ExportBookmarks', True), pv('SelectPdfVersion', 0),
            pv('ExportNotes', False), pv('Quality', 90)))
        doc.storeToURL(uno.systemPathToFileUrl(pdf_out), (pv('FilterName', 'writer_pdf_Export'), pv('FilterData', opzioni)))
        doc.close(True)
        try:
            desktop.terminate()
        except Exception:
            pass
    finally:
        try:
            proc.wait(timeout=20)
        except Exception:
            proc.kill()


if __name__ == '__main__':
    main()
