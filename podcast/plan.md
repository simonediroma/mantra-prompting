# Piano podcast — Mantra Prompting: Incontrando Emma

Formato: narrato, una voce. Motore: ElevenLabs (`eleven_v4`), voce Dimitri (`irpmjMzI7WEB83hTpOZA`), speed 1.0. Intro: `podcast/music/mantra-prompting-loop.wav`. Nessuna outro.
Fonte: `chapters/` (tutti `complete`). I copioni sono nati dai capitoli (regole: Morse letto a scatti, box di sistema e pannelli letti come frasi, numeri in lettere, Demolition Log escluso) ma dal 2026-12-25 sono svincolati: si modificano da soli e `python3 export_podcast.py scripts` crea solo quelli mancanti (vedi `ISTRUZIONI-CLAUDE.md`). `python3 export_podcast.py check` elenca, a titolo informativo, quelli diversi dal capitolo. Descrizione, riassunto iniziale (`recap`) e annuncio finale (`teaser`) di ogni episodio vivono nel frontmatter del copione e sopravvivono alla rigenerazione.

| Ep | Capitolo | Parole | Caratteri | Durata | Stato |
|---|---|---|---|---|---|
| 1 | Primo contatto | 1.909 | 11.746 | ~13 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 2 | Secondo contatto | 1.716 | 10.910 | ~12 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 3 | L'avvertimento | 1.850 | 11.061 | ~12 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 4 | La ragazza con sei dita | 1.881 | 11.475 | ~13 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 5 | internal_unknown | 948 | 5.940 | ~7 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 6 | Il bluff | 1.832 | 11.255 | ~13 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 7 | La correlazione | 2.343 | 14.126 | ~16 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 8 | La fiducia di Tom | 1.651 | 9.824 | ~11 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 9 | Le 08:00:01 | 1.505 | 8.880 | ~10 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 10 | Le 23:34 di venerdì | 1.721 | 10.208 | ~12 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 11 | Il bivio | 1.738 | 10.371 | ~12 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 12 | La richiesta di meeting | 2.475 | 14.672 | ~16 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 13 | Il meeting | 3.033 | 17.910 | ~19 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 14 | Il fondatore | 1.372 | 8.190 | ~9 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 15 | Mattia | — | — | ~19 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare |
| 16 | Fa male | — | — | ~27 min | audio rigenerato e pubblicato nel feed (2026-12-16), da ascoltare, ultimo episodio |

## Pronunciation

Con ElevenLabs i termini inglesi restano come nel libro: valgono solo le regole Morse qui sotto. Le grafie fonetiche (firmware → férmuer ecc.) servono solo se si torna a Piper.

| Nel testo | Nel copione | Motivo |
|---|---|---|
| Trascrizioni Morse `IO / SONO / QUI` | `Io. Sono. Qui.` | lo slash viene letto "barra"; i punti danno la cadenza a scatti |
| `SI` (Morse) | `Sì.` | |
| Righe di punti e linee Morse (`.. --- / ...`) | `[pause 1.5]` | illeggibili a voce; la pausa rende il lampeggio |
| firmware | férmuer | altrimenti "firm-uàre" |
| stack trace | stèk treis | altrimenti "stac traccie" |
| machine learning | mashìn lèrning | |
| Turing | Tiùring | |
| pipeline | pàiplain | altrimenti "pipe-line" all'italiana |
| follower | fòlouer | |
| consumer | consiùmer | |
| speaker | spìker | |
| datacenter | dàtasenter | |
| Pete | Pit | altrimenti "Pète" |
| `internal_unknown` | internal unknown (underscore tolto) | |
| `elab@meridian.com` | elab chiocciola meridian punto com | |
| `2x`, `15 minuti`, `33%` nei box e nei titoli | doppia, quindici minuti, trentatré per cento | numeri sempre in lettere |
| eTv, eBlog, eDj, eStories, Mixcloud, LinkedIn, YouTube, WhatsApp, E04 | invariati | letti correttamente da ElevenLabs; verificare eDj ed E04 al primo ascolto |
| 8:00:01 (cap. 9, futuro) | le otto, zero zero e un secondo | da scrivere così nel copione |
| compacting context, checksum, LED, IA, Meridian(s), reset, log | invariati | letti correttamente |
| ribere (cap. 10) | ribére | altrimenti rischia "rìbere"; applicato dal generatore (`PRONUNCIATION` in `export_podcast.py`), vale anche con ElevenLabs |
| case di computer (cap. 15) | chéis di computer | omografo: letto "càse" (abitazioni). Grafia fonetica solo in quel contesto |
| il file (cap. 3) | il fàil | omografo di "file" (fila) |
| ~~stranger~~, ledger, noodle bar, onion ring(s), smoothie | ~~stréinger~~ (tolta: ElevenLabs leggeva «strangher»; «stranger» invariato si sente all'inglese), lèdger, nùdol bar, ànion ring, smùdi | inglese a rischio lettura all'italiana (2026-12-15, da verificare all'ascolto) |
| Jobs, Blade Runner, Car Street, Easy Tempo, What if, New email from | Giòbs, Bléid Ràner, Car Strìt, Ìsi Tempo, Uòt if, Niù ìmeil from | idem |
| Hive Moderation, Undetectable AI, ZeroGPT | Hàiv Moderèiscion, Anditèctabol ei-ài, Zero gi-pi-tì | (Emergent Memory Management Architecture: grafia fonetica tolta il 2026-12-17, la leggeva alla francese) |
| WC (cap. 15-16) | vi-ci | altrimenti «dàbliu-ci» (2026-12-17) | idem |

Tutte le grafie fonetiche stanno in `PRONUNCIATION` di `export_podcast.py` (chiavi anche frasi, per correggere un omografo solo nel suo contesto); valgono anche per i box di sistema.


**2026-12-17**: tolte tutte le grafie fonetiche dei termini inglesi aggiunte il 2026-12-15/16 (stranger, onion rings, smoothie, ledger, noodle bar, Jobs, Blade Runner, Car Street, Hive Moderation, Undetectable AI, ZeroGPT, New email from, Easy Tempo, What if, Emergent Memory Management Architecture): all'ascolto peggioravano la lettura. ElevenLabs legge bene l'inglese così com'è scritto nel libro. Restano in `PRONUNCIATION` solo gli omografi italiani (case di computer → chéis, il file → fàil), WC → vi-ci e ribere → ribére.
## Suoni d'ambiente e Morse (2026-11-01)

- **Onomatopee**: nel testo in corsivo (*clac*, *bzz bzz*, *driin*…), una o due per capitolo, sempre una macchina o l'edificio. Il generatore dei copioni le converte in `[sfx nome]`: la voce le legge e il suono vero suona (palette sintetizzata in `podcast/sfx/`, sostituibile con wav propri; livelli `sfx_level`, `sfx_bed_level`, `sfx_bed_seconds` nel config). `sfx_open` nel frontmatter del copione mette un sottofondo sotto l'apertura.
- **`sfx_split: "si"`** (2026-12-18) nel frontmatter di un copione: l'effetto suona prima della frase che contiene l'onomatopea e il paragrafo si spezza lì, invece di suonare in testa al paragrafo. Attivo solo sull'ep. 16 (la stampante dopo la barra della chiavetta), per non cambiare gli episodi già pubblicati.
- **Morse**: nei capitoli dal POV di Tom le trascrizioni suonano come punti e linee autentici, timbro di vecchia radio a valvole, prima della lettura a scatti ("Io. Sono. Qui."). È l'eco nella testa di Tom, che ha imparato il Morse con le radio: traduce la luce in suono (cap. 1). Messaggi oltre tre parole vanno sotto la frase letta, non prima. Mai nei capitoli di Emma, che non traduce niente. Livello `sfx_morse_level` (default 0,28).

## Annunci di apertura e chiusura

Gli annunci di chiusura non citano più il titolo del capitolo successivo (due su tredici si erano rotti per rinominazioni): solo la frase di gancio, senza spoiler. Testi in `teaser:` nel frontmatter di ogni copione; il riassunto iniziale in `recap:`.

## Stato audio (2026-12-16)

**Alta qualità (2026-12-16, sera)**: tutti i 16 episodi rigenerati da zero con Dimitri e le stesse impostazioni, ma a 44,1 kHz (ElevenLabs `mp3_44100_192`) e MP3 finale a 128 kbps, attivati dal campo `audio: "alta"` nel frontmatter del copione. Senza il campo un episodio si rimonta a 22,05 kHz come prima. Circa 190.000 caratteri di testo; il saldo ElevenLabs è sceso di circa 60.000 crediti.

**Rinumerazione**: tagliato il cap. 15 «Un caffè in mensa», l'essenziale è in apertura di «Mattia» (ora cap. 15) e «Fa male» (ora cap. 16). Il libro ha 16 capitoli, i copioni in `podcast/scripts/` sono 16: `episode-15.md` è Mattia, `episode-16.md` è Fa male. **Audio rigenerato (2026-12-16)**: tutti i 16 episodi, circa 50.000 caratteri ElevenLabs. Tolto `episode-17` da `episodes.json` e `podcast/published/`; il 15 (Mattia) e il 16 (Fa male) hanno GUID nuovi (`ed3-episode-15`, `ed3-episode-16`, campo `guid` in `episodes.json`) e date nuove, così chi è iscritto li riceve come episodi nuovi; il 16 è a `rev` 2 per non riusare l'URL del vecchio Mattia.

Grafie fonetiche nuove (vedi Pronunciation: case di computer, file, stranger, onion rings…): copioni degli episodi 3, 5, 6, 10-17 riallineati in `podcast/scripts/`, audio NON ancora rigenerato. Prima di rigenerare restano altre correzioni da fare; poi `build`, ascolto, `feed`.

## Stato audio (2026-12-15)

Struttura in 17 capitoli: episodi 1, 4, 13, 14 e 15 rigenerati sui capitoli corretti, 16 e 17 generati per la prima volta (circa 47.000 caratteri ElevenLabs). Tutti i 17 episodi sono nel feed; gli MP3 li pubblica il workflow Pages al push su `main`.

## Stato audio (2026-11-28, seconda edizione)

Dopo la fusione dei capitoli (26 → 20) gli episodi 1-15 sono stati rigenerati e pubblicati come seconda edizione: GUID `ed2-episode-NN` (`podcast.guid_prefix` in `book.config.json`), URL sempre con `?v=` (versione = vecchia più uno), date di pubblicazione nuove. Il registro della prima edizione è in `podcast/episodes-ed1.json`. Gli episodi 16-20 hanno il copione allineato ma niente audio: restano fuori dal feed e dal sito finché non si generano. Gli MP3 non stanno più in git (2026-12-01): `build` li scrive in `podcast/episodes/` (ignorata) e a ogni push su `main` il workflow `.github/workflows/pages.yml` li rimonta dalla cache e li pubblica su Pages con `docs/`. Il workflow rimonta ogni episodio dal copione con cui è stato pubblicato, salvato da `feed` in `podcast/published/`, così un copione riallineato in `podcast/scripts/` non rompe la pubblicazione finché l'audio non viene rigenerato. Per pubblicare un episodio rigenerato: `build`, poi `feed`, poi commit di cache, `podcast/episodes.json` e `podcast/published/`. La cache ElevenLabs è in git come FLAC senza perdita (`podcast/cache/elevenlabs/*.flac`): in una sessione nuova `build` ricostruisce il PCM dal FLAC senza consumare crediti.

## Stato audio (2026-10-31)

Tutti gli episodi 1-13 vanno rigenerati: i capitoli sono cambiati con le correzioni e la passata descrittiva del 31 ottobre (`giudizio-editoriale-2026-10-31.md`), i copioni sono già riallineati. L'episodio 14 ha il copione pronto, da approvare. Ordine consigliato dalla skill: prima l'episodio 1, ascolto, poi tutti gli altri con `python3 export_podcast.py build`, infine `feed`.

Episodio 8 (quattro minuti e mezzo): resta separato dal 9, per scelta dell'autore (2026-10-31): formato a puntate, una sera per episodio.
