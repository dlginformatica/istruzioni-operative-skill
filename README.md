# istruzioni-operative-skill

Skill per Claude con il riferimento integrale delle istruzioni operative v.8.5.2: regole R0–R52, Execution Core, pacchetti di dominio P1–P8, protocollo di pre-flight, schema del sistema editoriale R25 e glossario. Il testo è diviso in un indice e sedici moduli a caricamento dinamico; dalla versione 8.5 la skill contiene anche il manuale, come modulo 17.

Versione: 8.5.2 (file `VERSION`). Data: 10 dicembre 2026. Classificazione: PUBBLICO.

Il file [`MANUALE.md`](MANUALE.md) spiega per esteso il principio di funzionamento, l'installazione e l'impiego nei progetti. È disponibile anche impaginato, in [PDF](MANUALE.pdf) e in [Word](MANUALE.docx).

## A che cosa serve

Le istruzioni di un Progetto Claude accettano al massimo 16.000 caratteri. Il corpus completo ne conta più di 90.000. La soluzione è a due strati:

1. il **nucleo**, un testo di circa 15.900 caratteri da incollare nelle istruzioni del Progetto, sempre caricato;
2. questa **skill**, che contiene il testo integrale di ogni regola e viene invocata all'inizio di ogni thread.

Con la skill installata nel Progetto non va caricato nessun altro file di regole. Il nucleo non è in questo repository: fa parte della release delle istruzioni operative ed è distribuito dal titolare insieme al configuratore.

## Come si carica

Il nucleo ordina a Claude di invocare la skill all'inizio di ogni thread (protocollo CAR). La skill fa leggere:

- **sempre** i moduli base 01, 02, 03, 05 e 06, che contengono il testo di tutte le regole R0–R52 salvo R25, R27 e R28, e il dettaglio operativo delle regole attive a ogni livello o da L1 e di R5 e R8;
- **a condizione** gli altri moduli: 04 per PDF formali, deliverable self-contained o livello L3; 07, 10 e 12 quando è attivo un pacchetto di dominio; 08, 15 e 16 all'avvio di un lavoro di livello L2 o L3 (15 e 16 contengono il dettaglio operativo delle regole che si applicano da L2); 09 se è attivato il sistema editoriale R25; 11 per il glossario; 13 per le note tecniche; 14 per il testo storico v.4.0 di R29 e R30; 17, cioè il manuale, quando l'utente chiede come si installa, si verifica, si aggiorna o si usa il sistema; 00 come indice.

La prima risposta di ogni thread si apre con la riga «Corpus v.8.5.2 caricato: moduli …» e l'elenco dei moduli letti. Il comando «verifica corpus» fa elencare i moduli letti e la versione della skill.

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `.claude/skills/istruzioni-operative/SKILL.md` | Istruzioni di caricamento e tabella dei moduli |
| `.claude/skills/istruzioni-operative/VERSION` | Versione della skill |
| `.claude/skills/istruzioni-operative/IDENTITA.md` | Riga d'identità della copia: nome, versione, codice di controllo, data |
| `.claude/skills/istruzioni-operative/.claude-plugin/plugin.json` | Dati del plugin per l'aggiornamento automatico da GitHub; non è nello zip di `dist/`, perché claude.ai rifiuta una skill che lo contiene |
| `.claude/skills/istruzioni-operative/references/` | Indice `00`, moduli `01`–`16` e manuale `17` |
| `.claude/skills/istruzioni-operative/scripts/conta_token.py` | Contatore per il preventivo dei token (R52) |
| `dist/istruzioni-operative.zip` | La stessa skill senza `.claude-plugin/`, pronta per il caricamento nell'account |
| `VERSION` | Versione del repository, uguale a quella della skill |
| `MANUALE.md` | Manuale di installazione, impiego nei progetti e principio di funzionamento; lo stesso testo è il modulo `17` della skill |
| `MANUALE.pdf`, `MANUALE.docx` | Lo stesso manuale impaginato (A4, sommario con numeri di pagina), generato da `MANUALE.md` |
| `tools/manuale/` | Strumento che rigenera il manuale impaginato |
| `CHANGELOG.md` | Storia delle versioni |
| `LICENSE` | Testo della licenza CC BY 4.0 |

## Installazione

**Via 1, skill di repository.** Collega questo repository al Progetto Claude (impostazioni del progetto, sezione dei repository). I thread caricano le skill che trovano nel percorso `.claude/skills/` dei repository collegati.

**Via 2, skill dell'account.** Scarica `dist/istruzioni-operative.zip` e caricalo nelle impostazioni delle skill di claude.ai. La skill vale per tutti i progetti dell'account. Non comprimere a mano la cartella della skill: contiene `.claude-plugin/plugin.json` e claude.ai la rifiuterebbe. Nelle impostazioni dell'account l'esecuzione del codice deve essere attiva.

**Via 3, Claude Code.** Copia la cartella `.claude/skills/istruzioni-operative/` nel tuo repository oppure in `~/.claude/skills/`.

In tutti i casi incolla il nucleo v.8.5.2 nelle istruzioni del Progetto: senza il nucleo la skill non viene invocata in modo sistematico.

## Manutenzione e aggiornamento

- La versione della skill (file `VERSION`) deve coincidere con quella scritta nel nucleo. Se differisce, Claude lo segnala nella prima risposta del thread.
- Con la via 1 l'aggiornamento arriva con il commit successivo e vale per i thread aperti dopo. Con le vie 2 e 3 va sostituita la copia installata con il nuovo zip o con la nuova cartella.
- Nucleo e skill si aggiornano insieme.
- I moduli non si modificano a mano: riproducono il testo delle regole del corpus v.6.4, con il dettaglio operativo recuperato dalla v.4.0 e dalla v.1.2, e cambiano solo con una nuova release del corpus.

**Manuale impaginato.** `MANUALE.pdf` e `MANUALE.docx` non si modificano a mano: si corregge `MANUALE.md` e si rigenerano con `python tools/manuale/impagina_manuale.py MANUALE.md . --nome MANUALE`. Occorrono Python 3 con il pacchetto `python-docx`, pandoc e LibreOffice. Lo strumento è stato provato in Linux, non in Windows. Nel frontespizio è scritta l'impronta SHA-256 del `MANUALE.md` da cui il documento è stato generato, calcolata sul file con fine riga LF.

## Limiti

Il caricamento è un'istruzione data al modello, non un vincolo tecnico: la riga di apertura serve a rendere visibile se è stato eseguito. Il comportamento dipende dalla piattaforma, che può cambiare il modo in cui carica le skill.

## Licenza

Il contenuto di questo repository è distribuito con licenza Creative Commons Attribuzione 4.0 Internazionale (CC BY 4.0); il testo integrale è nel file `LICENSE`. È consentito copiare, ridistribuire e modificare il materiale, anche a fini commerciali, a condizione di indicare l'autore (DLG Informatica, repository `dlginformatica/istruzioni-operative-skill`), di riportare un collegamento alla licenza e di segnalare le eventuali modifiche.

Nota sulla classificazione. I moduli `00` e `12` riproducono le intestazioni storiche del corpus v.6.4, che recano la dicitura «Classificazione: USO INTERNO». La dicitura documenta lo stato originario del corpus: il titolare ha riclassificato come PUBBLICO il contenuto di questo repository il 4 dicembre 2026.

## Novità della versione 8.0

La versione 8.0 aggiunge ai moduli il dettaglio operativo recuperato dal corpus esteso v.4.0 e dalla v.1.2, le regole R51 (cartella di ingresso dei materiali) e R52 (preventivo dei token delle istruzioni), il pacchetto P8 (manualistica tecnica), i moduli 13 (note tecniche) e 14 (testo storico v.4.0 di R29 e R30) e lo script `scripts/conta_token.py`. Il file `SKILL.md` riporta la tabella dei pesi in caratteri e in token stimati di ogni modulo.

## Novità della versione 8.1

La versione 8.1 non cambia il testo di alcuna regola. Sposta nei nuovi moduli a condizione 15 e 16 il dettaglio operativo delle regole che si applicano da L2, così che i moduli letti a ogni thread pesino meno: il preventivo per ogni thread scende da circa 45.000 a circa 33.000 token stimati.

## Novità della versione 8.2

La versione 8.2 non cambia il testo di alcuna regola. Riporta nel modulo base 02 il dettaglio operativo di R5 (quality gate) e di R8 (continuità tra sessioni), che la versione 8.1 aveva collocato nel modulo a condizione 15; il dettaglio di R20 resta nel modulo a condizione 16. Il preventivo per ogni thread sale da circa 33.500 a circa 34.900 token stimati.

## Novità della versione 8.3

La versione 8.3 non cambia il testo di alcuna regola né la collocazione del dettaglio. Aggiunge il file `MANUALE.md`, che non fa parte dei moduli e non viene caricato nei thread. Il preventivo per ogni thread resta di circa 34.900 token stimati.

## Novità della versione 8.4

La versione 8.4 non cambia il testo di alcuna regola né la collocazione del dettaglio. Accorcia la descrizione della skill (campo `description` di `SKILL.md`) a 186 caratteri, entro il limite di 200 indicato dal centro assistenza di Claude per le skill caricate nell'account; le condizioni di invocazione complete restano nel corpo di `SKILL.md` e nel nucleo. Chi ha installato la versione 8.3 sostituisce l'intera cartella della skill e il nucleo del progetto.

## Novità della versione 8.5

La versione 8.5 non cambia il testo di alcuna regola né la collocazione del dettaglio. Porta il manuale nella skill come modulo a condizione 17 (`references/17_manuale-installazione-impiego-funzionamento.md`), letto quando l'utente chiede come si installa, si verifica, si aggiorna o si usa il sistema; il manuale descrive e non prescrive, e in caso di divergenza prevalgono il nucleo e i moduli 01–16. Il file `MANUALE.md` resta nella radice del repository con lo stesso testo. La descrizione della skill è riscritta con la dicitura «Da invocare a inizio thread» e misura 188 caratteri. Il preventivo per ogni thread passa da 34.788 a 34.961 token stimati, per le righe di `SKILL.md` che indicano il nuovo modulo; con il manuale caricato vale 51.076. Chi ha installato la versione 8.4 sostituisce l'intera cartella della skill e il nucleo del progetto.

## Novità della versione 8.5.1

La versione 8.5.1 non cambia il testo di alcuna regola né la collocazione del dettaglio. Dà alla skill, al nucleo, al configuratore e all'app lo stesso numero di versione, quello del corpus. La skill esce in una sola confezione, uguale per il repository, per l'account e per il catalogo: alla cartella si aggiungono `IDENTITA.md`, con la riga d'identità della copia, e `.claude-plugin/plugin.json`, per l'aggiornamento automatico; l'intestazione di `SKILL.md` dichiara licenza e versione. Nel nucleo, in CAR.3, il rinvio «(file `VERSION`)» diventa «(`VERSION`)» per restare entro 16.000 caratteri. Il preventivo per ogni thread passa a 35.014 token stimati. Chi ha installato la versione 8.5 sostituisce l'intera cartella della skill e il nucleo del progetto.

## Novità della versione 8.5.2

La versione 8.5.2 non cambia il testo di alcuna regola né la collocazione del dettaglio. Corregge la confezione per l'account: claude.ai rifiuta una skill che contiene `.claude-plugin/plugin.json`, quindi lo zip di `dist/` non lo contiene più. Il file resta nella cartella `.claude/skills/istruzioni-operative/`, dove serve al plugin di Claude Code. Il manuale indica che nelle impostazioni dell'account l'esecuzione del codice deve essere attiva e come riconoscere lo zip rifiutato. Il preventivo per ogni thread è di 35.016 token stimati. Chi ha installato la versione 8.5.1 sostituisce l'intera cartella della skill e il nucleo del progetto.
