# istruzioni-operative-skill

Skill per Claude con il riferimento integrale delle istruzioni operative v.8.1: regole R0–R52, Execution Core, pacchetti di dominio P1–P8, protocollo di pre-flight, schema del sistema editoriale R25 e glossario. Il testo è diviso in dodici moduli a caricamento dinamico.

Versione: 8.1 (file `VERSION`). Data: 4 dicembre 2026. Classificazione: PUBBLICO.

## A che cosa serve

Le istruzioni di un Progetto Claude accettano al massimo 16.000 caratteri. Il corpus completo ne conta più di 90.000. La soluzione è a due strati:

1. il **nucleo**, un testo di circa 15.700 caratteri da incollare nelle istruzioni del Progetto, sempre caricato;
2. questa **skill**, che contiene il testo integrale di ogni regola e viene invocata all'inizio di ogni thread.

Con la skill installata nel Progetto non va caricato nessun altro file di regole. Il nucleo non è in questo repository: fa parte della release delle istruzioni operative ed è distribuito dal titolare insieme al configuratore.

## Come si carica

Il nucleo ordina a Claude di invocare la skill all'inizio di ogni thread (protocollo CAR). La skill fa leggere:

- **sempre** i moduli base 01, 02, 03, 05 e 06, che contengono il testo di tutte le regole R0–R52 salvo R25, R27 e R28;
- **a condizione** gli altri moduli: 04 per PDF formali, deliverable self-contained o livello L3; 07, 10 e 12 quando è attivo un pacchetto di dominio; 08 all'apertura di un progetto di livello L2 o L3; 09 se è attivato il sistema editoriale R25; 11 per il glossario; 00 come indice.

La prima risposta di ogni thread si apre con la riga «Corpus v.8.1 caricato: moduli …» e l'elenco dei moduli letti. Il comando «verifica corpus» fa elencare i moduli letti e la versione della skill.

## Struttura del repository

| Percorso | Contenuto |
|---|---|
| `.claude/skills/istruzioni-operative/SKILL.md` | Istruzioni di caricamento e tabella dei moduli |
| `.claude/skills/istruzioni-operative/VERSION` | Versione della skill |
| `.claude/skills/istruzioni-operative/references/` | Indice `00` e moduli `01`–`12` |
| `dist/istruzioni-operative.zip` | La stessa skill, pronta per il caricamento nell'account |
| `VERSION` | Versione del repository, uguale a quella della skill |
| `CHANGELOG.md` | Storia delle versioni |

## Installazione

**Via 1, skill di repository.** Collega questo repository al Progetto Claude (impostazioni del progetto, sezione dei repository). I thread caricano le skill che trovano nel percorso `.claude/skills/` dei repository collegati.

**Via 2, skill dell'account.** Scarica `dist/istruzioni-operative.zip` e caricalo nelle impostazioni delle skill di claude.ai. La skill vale per tutti i progetti dell'account.

**Via 3, Claude Code.** Copia la cartella `.claude/skills/istruzioni-operative/` nel tuo repository oppure in `~/.claude/skills/`.

In tutti i casi incolla il nucleo v.8.1 nelle istruzioni del Progetto: senza il nucleo la skill non viene invocata in modo sistematico.

## Manutenzione e aggiornamento

- La versione della skill (file `VERSION`) deve coincidere con quella scritta nel nucleo. Se differisce, Claude lo segnala nella prima risposta del thread.
- Con la via 1 l'aggiornamento arriva con il commit successivo e vale per i thread aperti dopo. Con le vie 2 e 3 va sostituita la copia installata con il nuovo zip o con la nuova cartella.
- Nucleo e skill si aggiornano insieme.
- I moduli non si modificano a mano: riproducono il testo del corpus v.6.4 e cambiano solo con una nuova release del corpus.

## Limiti

Il caricamento è un'istruzione data al modello, non un vincolo tecnico: la riga di apertura serve a rendere visibile se è stato eseguito. Il comportamento dipende dalla piattaforma, che può cambiare il modo in cui carica le skill.

## Licenza

Il contenuto di questo repository è distribuito con licenza Creative Commons Attribuzione 4.0 Internazionale (CC BY 4.0); il testo integrale è nel file `LICENSE`. È consentito copiare, ridistribuire e modificare il materiale, anche a fini commerciali, a condizione di indicare l'autore (DLG Informatica, repository `dlginformatica/istruzioni-operative-skill`), di riportare un collegamento alla licenza e di segnalare le eventuali modifiche.

Nota sulla classificazione. I moduli `00` e `12` riproducono le intestazioni storiche del corpus v.6.4, che recano la dicitura «Classificazione: USO INTERNO». La dicitura documenta lo stato originario del corpus: il titolare ha riclassificato come PUBBLICO il contenuto di questo repository il 4 dicembre 2026.

## Novità della versione 8.0

La versione 8.0 aggiunge ai moduli il dettaglio operativo recuperato dal corpus esteso v.4.0 e dalla v.1.2, le regole R51 (cartella di ingresso dei materiali) e R52 (preventivo dei token delle istruzioni), il pacchetto P8 (manualistica tecnica), i moduli 13 (note tecniche) e 14 (testo storico v.4.0 di R29 e R30) e lo script `scripts/conta_token.py`. Il file `SKILL.md` riporta la tabella dei pesi in caratteri e in token stimati di ogni modulo.

## Novità della versione 8.1

La versione 8.1 non cambia il testo di alcuna regola. Sposta nei nuovi moduli a condizione 15 e 16 il dettaglio operativo delle regole che si applicano da L2, così che i moduli letti a ogni thread pesino meno: il preventivo per ogni thread scende da circa 45.000 a circa 33.000 token stimati.
