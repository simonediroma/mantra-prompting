Rispondimi in italiano, con risposte brevi.

## Compito

Fondere e rinumerare i capitoli di "Mantra Prompting" da 26 a 20, secondo la sezione 3 di `analisi-ritmo-2026-11-28.md`. L'asciugatura (sessione del 2026-11-28) è finita e già su `main`: il testo dei capitoli è quello definitivo. Questa fase **cuce**, non taglia e non riscrive.

## Prima di cominciare

1. Allinea il branch a `main`.
2. Leggi:
   - `analisi-ritmo-2026-11-28.md`, sezione 3 (tabella della nuova numerazione) e sezione 4 (elementi ripresi più avanti);
   - `style-guide.md`, `style-rules.md` (R1-R16), `voice-reference.md`;
   - i profili in `characters/`;
   - le voci "Asciugatura — 2026-11-28" e "Controllo regole" nei Demolition Log dei capitoli: dicono cosa l'autore ha scelto di tenere.

## Il libro

È un libro unico: la divisione in Libro 1 e Libro 2 è abbandonata. Le note che parlano di "Libro 1/2" vanno lette come prima e seconda metà.

## Le fusioni

| Nuovo | Vecchi | Titolo (da decidere con l'autore) |
|---|---|---|
| 1 | 1 | Primo contatto |
| 2 | 2 + 3 | |
| 3 | 4 + 5 | |
| 4 | 6 + 7 | |
| 5 | 8 + 9 | |
| 6 | 10 + 11 | |
| 7 | 12 + 13 | |
| 8-20 | 14-26 | titoli invariati |

Non fondere 14+15 né 25+26: l'autore le ha escluse (il 26 resta la chiusa breve).

## Regole per cucire

- **Si cuce, non si riscrive.** Il testo di ogni capitolo resta com'è. Si tocca solo il punto di giunzione: l'ultima frase del primo e la prima del secondo, quanto basta perché il passaggio sia legato (R2, R5) e non ripeta un fatto o un'apertura di scena (R12, "ogni fatto una volta").
- Se tra i due capitoli c'è un salto di tempo o di luogo, lo stacco di scena resta visibile (riga vuota o `***`, scegli una forma con l'autore e usala sempre).
- **Ripetizioni a cavallo della giunzione**: "dodici anni", il liceo di Pete, "ginocchia in bocca", "tre mesi" possono comparire una volta per capitolo; dopo la fusione due occorrenze vicine vanno segnalate all'autore, non tolte d'ufficio.
- **Frontmatter**: un solo `title`, `version` 1.0 del capitolo nuovo, `revised` alla data del giorno, `claim` e `summary` uniti in uno (si accorciano, non si inventano), campo `merged_from` con i due file e le loro versioni.
- **Demolition Log**: si conservano entrambi, uno sotto l'altro, con un titolo che dice da quale capitolo vengono, più una voce "Fusione — AAAA-MM-GG (v1.0)".
- Rispetta sempre R1-R16, nessuna ", e" in narrazione, nessun trattino lungo, numeri in lettere, "mail" e mai "email".

## Decisioni da rispettare (prese nella sessione dell'asciugatura)

- **Tratti dei personaggi**: tutti quelli segnati nei profili e ripristinati nei Demolition Log restano. Tra gli altri: la stanza singola e il metodo di Tom (cap. 14), "Non gli interessava la morte in sé" (cap. 6), l'emozione prima e l'analisi dopo di Emma (cap. 10, 12, 13), il coraggio di dire l'ultima parola (cap. 22), il liceo, l'armadietto e il salto mancato di Pete (cap. 19, 23, 24).
- **Il calcolo della velocità doppia** lo deduce solo Tom (cap. 7); dal POV di Emma è stato tolto (cap. 13). Non reintrodurlo.
- **Il lotto del ricondizionamento** arriva sul nastro, un apparecchio alla volta (cap. 6): tutto passa dal nastro, nessun carrello in laboratorio.
- **La regola della mela** resta sottesa: è una richiesta diretta di Emma (cap. 22) e non va spiegata. Seme da decidere con l'autore: riusarla come segno di riconoscimento dei poliziotti quando fermano Tom (cap. 25, che diventa il 19).
- **Massime comiche tenute dall'autore**: «Sembrano tutti bravi uomini, quelli che aspettano» (cap. 21) e le massime di Pete nel cap. 23. Non toglierle.
- **POV onnisciente** nell'ultimo paragrafo del cap. 26: voluto, non toccarlo.

## Rinumerazione a cascata

Dopo le fusioni, aggiorna i riferimenti "cap. N" alla nuova numerazione in:

- nomi dei file in `chapters/` (`NN-titolo.md`, con `git mv` per conservare la storia);
- `outline.md`, `book-memory.md`, `mappa-eventi.md`, `characters/*.md`, `grafo/`;
- i rimandi interni nei Demolition Log e nei frontmatter (`claim`, `summary`);
- `podcast/plan.md` e `podcast/episodes.json` (solo il piano, vedi sotto).

Prima di rinominare, fai una tabella vecchio → nuovo e mostrala all'autore. Cerca i rimandi con grep (`cap\. [0-9]+`, `capitolo [0-9]+`, `G[0-9]+` per i giorni non cambia).

## Procedura

1. Proponi una fusione alla volta: mostra la giunzione (ultime due frasi del primo, prime due del secondo) prima e dopo, il titolo proposto e il frontmatter unito.
2. **Aspetta l'approvazione.** Applica solo quello che l'autore approva.
3. Un commit per fusione, poi push.
4. Finite le sei fusioni, proponi la tabella della rinumerazione; dopo l'approvazione rinomina e aggiorna i riferimenti, un commit per gruppo di file.
5. Alla fine, conta le parole per capitolo (escluso il Demolition Log) e mostra la tabella finale.

## Da non fare

- Non modificare il testo dei capitoli fuori dai punti di giunzione.
- Non rigenerare copioni né episodi del podcast (`podcast/scripts/`, `docs/episodes/`, `docs/feed.xml`, `podcast/feed.xml`): è la fase successiva. Aggiorna solo il piano.
- Non aprire pull request.
