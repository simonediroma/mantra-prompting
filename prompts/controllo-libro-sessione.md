Rispondimi in italiano, con risposte brevi.

## Compito

Controllo completo di "Mantra Prompting" dopo la chiusura del libro (sessione del 2026-12-01/15). Il libro ha **17 capitoli**: l'ultimo, `chapters/17-fa-male.md`, fonde i vecchi cap. 17-20 (La vellutata di zucca, Il foglio, Riciclaggio, Fa male) in un unico capitolo a punti di vista alternati, già rivisto scena per scena con l'autore. Il testo dei capitoli è quello approvato: questa fase **controlla e allinea**, non riscrive.

## Prima di cominciare

1. Allinea il branch a `main`.
2. Leggi `style-guide.md`, `style-rules.md` (R1-R16), `voice-reference.md`, i profili in `characters/` e le ultime voci dei Demolition Log dei cap. 1, 16 e 17 (2026-12-01/15): dicono cosa l'autore ha scelto.

## Da fare

1. **Rimandi alla vecchia numerazione**: aggiorna "cap. 18", "cap. 19", "cap. 20" (e i vecchi titoli Il foglio, Riciclaggio, La vellutata di zucca) in `outline.md`, `book-memory.md`, `mappa-eventi.md`, `characters/*.md`, `style-guide.md`, `voice-sample.md`, `grafo/`. Cerca con grep `cap\. 1[789]|cap\. 20|Ch\. 2[2-6]`.
2. **Note superate in `book-memory.md`** (allinea al testo, non il contrario):
   - Tom non si mette in malattia: semplicemente non va al lavoro (cap. 17).
   - La stampante *Dalla Mela* compare solo nel cap. 17; nel cap. 16 il sotterraneo non ha ventilatori, frecce, anello, né cella con le quattro poltrone.
   - La rivelazione della cover di *Vacanze romane* (prevista nel cap. 16) è stata tolta: da decidere con l'autore se rinunciarci o spostarla.
   - La mail da autistici.org la tirano fuori gli agenti nel cap. 17; nel cap. 16 l'invito arriva da "una mailing list hacktivista".
   - "Calibra l'audio. Sono qui" vive solo nel cap. 17 (eco del cap. 1).
   - Il bazar è a pochi isolati da casa di Tom (a piedi), è maggio, la Tabella di Conversione è privata di Pete (`characters/pete.md`).
3. **Controllo cross-capitolo** (`/ghost-writer:consistency-check` o `revise` sul libro intero): continuità di oggetti, luoghi, orari e nomi tra i cap. 1-17; regole R1-R16, nessuna ", e" in narrazione, nessun trattino lungo, numeri in lettere, "mail" e mai "email".
4. **Eco da valutare con l'autore**: il cap. 14 spiega il mantra prompting con "la differenza si consuma", il cap. 16 ora con "le risposte iniziano a convergere, fino a collassare e diventare deterministiche".
5. **Podcast**: i copioni in `podcast/scripts/` sono allineati ai capitoli; gli episodi 1 e 15 pubblicati vanno rigenerati (circa 5.400 caratteri nuovi su ElevenLabs), i 16-17 non sono mai stati generati. Non rigenerare senza il via dell'autore. Il workflow Pages rimonta gli audio pubblicati da `podcast/published/` (vedi `podcast/plan.md`).

## Regole

- Proponi un gruppo di correzioni alla volta e aspetta l'approvazione; un commit per gruppo, poi push.
- Non modificare il testo dei capitoli fuori da quello che l'autore approva.
- Non aprire pull request se l'autore non lo chiede.
