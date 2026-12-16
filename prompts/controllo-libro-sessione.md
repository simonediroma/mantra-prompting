Rispondimi in italiano, con risposte brevi.

## Compito

Controllo completo di "Mantra Prompting" dopo la chiusura del libro (sessione del 2026-12-01/15). Il libro ha **16 capitoli** (dal 2026-12-16: tagliato «Un caffè in mensa», assorbito nei cap. 15-16): l'ultimo, `chapters/16-fa-male.md`, fonde i vecchi cap. 17-20 (La vellutata di zucca, Il foglio, Riciclaggio, Fa male) in un unico capitolo a punti di vista alternati, già rivisto scena per scena con l'autore. Il testo dei capitoli è quello approvato: questa fase **controlla e allinea**, non riscrive.

## Prima di cominciare

1. Allinea il branch a `main`.
2. Leggi `style-guide.md`, `style-rules.md` (R1-R16), `voice-reference.md`, i profili in `characters/` e le ultime voci dei Demolition Log dei cap. 1, 16 e 17 (2026-12-01/15): dicono cosa l'autore ha scelto.

## Da fare

1. **Già fatto il 2026-12-15**: rimandi alla vecchia numerazione e note superate in `outline.md`, `book-memory.md`, `characters/`, `style-guide.md`, `voice-sample.md`, `mappa-eventi.md` (restano con la numerazione dell'epoca solo i diari di sessione e le voci datate). Decisioni dell'autore: niente rivelazione di *Vacanze romane*; il mantra prompting resta detto per immagine nel cap. 14 e in termini tecnici nel cap. 16. Verifica soltanto che non sia sfuggito niente (grep `cap\. 1[89]|cap\. 2[0-6]|Ch\. 2[2-6]` fuori dai diari).
2. **Grafo**: copre i cap. 1-13; il cap. 1 è cambiato (v3.8), quindi `python3 grafo/build_grafo.py` segnalerà le schede da riverificare. Estenderlo ai cap. 14-17 solo se l'autore lo chiede.
3. **Controllo cross-capitolo** (`/ghost-writer:consistency-check` o `revise` sul libro intero): continuità di oggetti, luoghi, orari e nomi tra i cap. 1-16; regole R1-R16, nessuna ", e" in narrazione, nessun trattino lungo, numeri in lettere, "mail" e mai "email".
4. **Podcast**: i copioni in `podcast/scripts/` sono allineati ai capitoli; gli episodi 1 e 15 pubblicati vanno rigenerati (circa 5.400 caratteri nuovi su ElevenLabs), i 16-17 non sono mai stati generati. Non rigenerare senza il via dell'autore. Il workflow Pages rimonta gli audio pubblicati da `podcast/published/` (vedi `podcast/plan.md`).

## Regole

- Proponi un gruppo di correzioni alla volta e aspetta l'approvazione; un commit per gruppo, poi push.
- Non modificare il testo dei capitoli fuori da quello che l'autore approva.
- Non aprire pull request se l'autore non lo chiede.
