# Changelog

## 7.2 — 4 dicembre 2026

Prima versione pubblicata in questo repository.

- I moduli del riferimento integrale stanno solo nella skill: nel Progetto non va caricato altro.
- Caricamento dinamico: moduli base 01, 02, 03, 05 e 06 all'inizio di ogni thread; moduli 04, 07, 08, 09, 10, 11 e 12 al ricorrere della loro condizione.
- Aggiunto il file `VERSION` e il controllo di coerenza fra la versione della skill e quella del nucleo.
- Testo dei moduli invariato rispetto al corpus v.6.4.

## Versioni precedenti, non pubblicate qui

- 7.1: lettura integrale di tutti i moduli all'inizio di ogni thread; moduli disponibili sia come file del progetto sia nella skill.
- 7.0: prima divisione del corpus v.6.4 in nucleo e riferimento, per il limite di 16.000 caratteri delle istruzioni dei Progetti Claude.

## 8.0 — 4 dicembre 2026

- Dettaglio operativo delle regole R0–R24, R26, R27, R28, R31 e dei pacchetti P1, P3–P7 recuperato dal corpus esteso v.4.0; cinque voci della v.1.2 come sotto-regole (R3.4.1, R5.6, R9.17, R19.6, R23.6) e otto come note tecniche (modulo 13).
- Nuove regole R51 (cartella di ingresso dei materiali) e R52 (preventivo dei token delle istruzioni); nuovo pacchetto P8 (manualistica tecnica).
- Nuovi moduli 13 e 14; nuovo script `scripts/conta_token.py`; tabella dei pesi in `SKILL.md`.
- Il testo delle regole della v.6.4 non è stato modificato.

## 8.1 — 4 dicembre 2026

- Dettaglio operativo delle regole attive da L2 (R0–R5, R8, R10, R12, R13, R51; R14, R15, R16, R20, R24, R26) spostato dai moduli base 02 e 03 ai nuovi moduli a condizione 15 e 16, senza modifiche al testo.
- `scripts/conta_token.py`: i livelli L2 e L3 aggiungono i moduli 15 e 16.
- Tabella dei pesi e profili di caricamento di `SKILL.md` rigenerati.

## 8.2 — 4 dicembre 2026

- Dettaglio operativo di R5 e di R8 riportato dal modulo a condizione 15 al modulo base 02, senza modifiche al testo; il dettaglio di R20 resta nel modulo a condizione 16.
- Il modulo 15 contiene il dettaglio di R0, R1, R2, R3, R4, R10, R12, R13, R51.
- Tabella dei pesi e profili di caricamento di `SKILL.md` rigenerati.
- `README.md`: descrizione dei moduli 13–16, dello script e del file `LICENSE` allineata al contenuto del repository.

## 8.3 — 4 dicembre 2026

- Nuovo file `MANUALE.md`: principio di funzionamento, installazione, impiego nei progetti, mappa delle regole, pesi dei moduli, glossario essenziale.
- Nessuna modifica al testo delle regole e alla collocazione del dettaglio; intestazioni dei moduli, `SKILL.md` e `VERSION` portati alla versione 8.3; nota di migrazione v.8.2 → v.8.3 nel modulo 12.
- `README.md`: rinvio al manuale.

## 8.4 — 5 dicembre 2026

Descrizione della skill accorciata da 575 a 186 caratteri, entro il limite di 200 del centro assistenza. Numero di versione 8.4 in `VERSION`, `SKILL.md`, intestazioni dei moduli e nucleo; nota di migrazione nel modulo 12; tabella dei pesi di `SKILL.md` aggiornata. Nessuna regola modificata.

## Manuale impaginato — 7 dicembre 2026

- Nuovi file `MANUALE.pdf` e `MANUALE.docx`: il manuale della release v.8.4.4 impaginato in formato A4, 22 pagine, con frontespizio, sommario e segnalibri. Il testo è quello di `MANUALE.md`.
- Nuova cartella `tools/manuale/` con lo strumento che li rigenera.
- La skill e il file `VERSION` non cambiano: versione 8.4.

## 8.5 — 8 dicembre 2026

- Nuovo modulo a condizione `references/17_manuale-installazione-impiego-funzionamento.md`: il manuale entra nella skill e viene letto quando l'utente chiede come si installa, si verifica, si aggiorna o si usa il sistema. Descrive e non prescrive: in caso di divergenza prevalgono il nucleo e i moduli 01–16.
- Descrizione della skill riscritta con la dicitura «Da invocare a inizio thread»: 188 caratteri.
- `SKILL.md`: riga del modulo 17 nella tabella dei moduli e in quella dei pesi, nuovo profilo di caricamento; `scripts/conta_token.py`: condizione del modulo 17; modulo 00: riga di indice; modulo 12: nota di migrazione v.8.4 → v.8.5.
- `MANUALE.md`, `MANUALE.pdf` e `MANUALE.docx` aggiornati alla versione 8.5; `README.md` aggiornato.
- Nessuna modifica al testo delle regole. Numero di versione 8.5 in `VERSION`, `SKILL.md`, intestazioni dei moduli e nucleo.

## 8.5.1 — 9 dicembre 2026

- Numero di versione unico: skill, nucleo, configuratore e app portano 8.5.1.
- Confezione unica della skill: nuovi file `IDENTITA.md` e `.claude-plugin/plugin.json`; intestazione di `SKILL.md` con licenza (CC-BY-4.0) e versione.
- Nucleo: in CAR.3 il rinvio «(file `VERSION`)» diventa «(`VERSION`)», per restare entro 16.000 caratteri.
- Modulo 12: nota di migrazione v.8.5 → v.8.5.1. Manuale (modulo 17, `MANUALE.md`, `MANUALE.pdf`, `MANUALE.docx`) aggiornato alla 8.5.1.
- Nessuna modifica al testo delle regole.

## 8.5.2 — 10 dicembre 2026

- Zip della skill per l'account (`dist/istruzioni-operative.zip`) senza `.claude-plugin/plugin.json`, che claude.ai rifiuta («A skill cannot contain a plugin manifest»). Il file resta nella cartella della skill.
- Manuale (modulo 17, `MANUALE.md`, `MANUALE.pdf`, `MANUALE.docx`): requisito dell'esecuzione del codice, avvertenza sullo zip rifiutato, due righe nella tabella dei problemi tipici, versione 8.5.2.
- Modulo 12: nota di migrazione v.8.5.1 → v.8.5.2. Numero di versione 8.5.2 in `VERSION`, `SKILL.md`, `IDENTITA.md`, `plugin.json`, intestazioni dei moduli e nucleo.
- Nessuna modifica al testo delle regole.
