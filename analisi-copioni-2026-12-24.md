# Analisi dei copioni dell'audiolibro — Mantra Prompting

Analisi dei 16 copioni (`podcast/scripts/episode-01…16.md`, 33.056 parole, letti per intero), con confronto mirato ai capitoli sorgente e ai documenti esistenti (`frasi-di-troppo.md`, `report-rincari-2026-11-21.md`, `analisi-ritmo-2026-11-28.md`, `giudizio-editoriale-2026-10-31.md`, `podcast/plan.md`). Dettaglio per episodio in appendice.

## Il fatto preliminare che cambia la diagnosi

I copioni sono **quasi verbatim dai capitoli**: frontmatter (recap/teaser), numeri in lettere, box di sistema letti come frasi, Morse a scatti. Non esiste un secondo strato di tagli "da podcast". Quindi fluidità e rincari non sono un difetto dell'adattamento audio: sono nel sorgente, dopo le fusioni (26 → 20 → 16 capitoli), l'asciugatura del 2026-11-28 e la passata `frasi-di-troppo` del 2026-12-16. L'ascolto non crea il problema: lo amplifica, perché in lettura l'occhio salta la glossa, in audio la si paga per intero, in tempo reale, senza poter tornare indietro.

Corollario pratico: ogni correzione va fatta nei `chapters/` e i copioni rigenerati, come prevede già il flusso del progetto.

## Verdetto sulle tre ipotesi di Simone

### 1. Fluidità venuta meno dopo tagli e accorpamenti — confermata a metà, con geografia precisa

Le cuciture vere esistono e sono localizzabili: ep. 2 (Tom guarda l'ora prima di toccare un apparecchio che poi non tocca mai; salto di tre mesi), ep. 3 (regola dei cinque minuti orfana sulle giunture telefonata/turno/video), ep. 5 (chiude su esposizione dopo il climax del box), ep. 6 (Emma senza nome per tre paragrafi in apertura), ep. 7 (cucitura interna senza pausa né stacco), ep. 10 (riavvolgimento temporale non segnalato), ep. 11 (attesa interrotta dal ritratto di Pete), ep. 12 (Pete torna alle 08:01 dopo l'invito delle dieci; "presenza" spiegata tre volte tra POV), apertura dell'ep. 15 (cinque salti in due paragrafi, Pete in mensa senza causa, «cotoletta tagliata a quadratini» orfana del vecchio cap. 15 tagliato), ep. 16 fuso (notte raccontata due volte, «secondo panino» senza primo: orfano netto del taglio). Ai confini tra episodi mancano due gesti mai mostrati: Tom che scrive a Elab (tra 05 e 06) ed Emma che scrive le scuse (tra 07 e 08).

Ma la perdita principale non è mancanza di raccordi: è **eccesso di raccordi esplicativi** tra un evento e l'altro. Dove non c'è accorpamento vero (ep. 13, 14) il testo è fluido, e il taglio lo ha migliorato. La sensazione di "non scorre" viene più spesso dal cambio di marcia — scena → blocco di ragionamento → scena — che dalla frase rotta.

### 2. Frasi che rincarano la dose, mano pesante, suspense scaricata — confermata, con correzione di meccanismo

**Censimento** (criterio rigoroso: solo frasi davvero ridondanti rispetto a ciò che la scena ha già dato; esclusi recap/teaser, prime spiegazioni necessarie, indizi voluti, battute riuscite):

| Episodi | a spiega il mostrato | b anticipa | c tema sottolineato | d emozione nominata | e riassume/ripete | Totale | /1.000 parole |
|---|---|---|---|---|---|---|---|
| 01–04 (7.283 par.) | 17 | 4 | 9 | 5 | 10 | 45 | 6,2 |
| 05–08 (6.947 par.) | 26 | 6 | 10 | 9 | 13 | 64 | 9,2 |
| 09–12 (7.739 par.) | 25 | 2 | 7 | 3 | 18 | 55 | 7,1 |
| 13–16 (11.087 par.) | 43 | 5 | 13 | 11 | 26 | 98 | 8,8 |
| **Totale (33.056)** | **111** | **17** | **39** | **28** | **67** | **262** | **7,9** |

Un rincaro ogni ~126 parole: in ascolto, uno ogni 45–55 secondi. E questi sono i **residui dopo** due passate dedicate (`report-rincari` 2026-11-21: 78 casi nei vecchi cap. 1–19; `frasi-di-troppo` 2026-12-16: ~90 voci, in gran parte già applicate). Il fenomeno è stato già ridotto molto; ciò che resta è la parte più difficile da vedere perché non è più la battuta in coda: è la glossa strutturale.

La correzione di meccanismo: **il narratore non anticipa quasi mai** (b = 17/262, il 6%). Non spoilera e non sentimentalizza molto (d = 28). Ciò che fa, nel 68% dei casi (a+e = 178), è **tradurre a posteriori**: beat riuscito → frase che lo rispiega. Forme tipiche:

- **Didascalia dopo il documento**: box, mail, tabella, cartello vengono letti e subito parafrasati in prosa (ep. 05 box, 06 e 08 mail, 07 numeri del box ripetuti, 13 didascalia dopo il cartello SALVARLA — già segnalata nel report del 2026-11-21 e ancora presente).
- **Blocco di ragionamento interposto tra due eventi**: è così che la suspense si scarica davvero, non con la singola anticipazione. Ep. 01: ~140 parole di ragionamento difensivo tra «Io. Sono. Qui.» e la domanda successiva. Ep. 04: deviazione Matia Bazar/Sardegna/Vardju (~200 parole) tra «premette invio» e i risultati YouTube. Ep. 07: indagine su Tom tra foto e curva. Ep. 08: solitudine e pausa pranzo tra mail e risposta. Ep. 10: la Mela Morsicata tra decisione e mail. Ep. 11: biografia di Pete prima del riepilogo. Ep. 12: avatar tra invito e accettazione. Ep. 15: blocco «prescelto» dopo la rivelazione. Ep. 16: honeypot di Pankow spiegato tre volte.
- **Ripetizione tra episodi**: compattamento spiegato 5 volte in 3 episodi, mantra 2, prescelto 3, "presenza" 3 volte tra POV. In un audiolibro a puntate un promemoria serve, ma qui la ripetizione è intera, non un richiamo.
- **Emozione nominata con attenuazione** (ep. 05–08 soprattutto): «qualcosa che somigliava molto alla paura», «che non avrebbe saputo come chiamare», «una sensazione piccola e tiepida, come il sollievo» — mentre il gesto (mezzo giro di cacciavite, controlli della casella) l'aveva già data.

Le poche anticipazioni vere sono però nei punti peggiori: ep. 03, la valenza del messaggio del video è svelata («andava nella direzione opposta») *prima* che il Morse suoni; ep. 04, «quella che nessun cliente vivo avrebbe mai potuto generare» anticipa «decesso cliente» di una riga. E i teaser, fuori conteggio, anticipano più del testo (specie ep. 12: pennarello e sette foto).

Dove la mano è più pesante: **nei paragrafi di giuntura** — aperture, transizioni, chiuse di paragrafo, istante subito dopo la rivelazione. Cioè dove l'ascoltatore decide se restare. Nelle scene la mano è spesso leggera: indizi in azione e dialogo (scheda cliente ep. 02, «non voleva» della signora Voss ep. 03, «guardami a velocità doppia» ep. 04), sospensioni riuscite («Rimase a fissare il foglio», «Aveva fame», squillo a vuoto, «Pete.», «Sette scatti bastavano», interferenza finale senza glossa). Densità per episodio: min ep. 01 (5,0/1.000), max ep. 08 (10,1) e 16 (9,7); cresce dove il personaggio pensa molto o legge documenti, e verso il finale, dove la suspense è massima e il costo del rincaro è più alto.

**È una firma di Claude?** Sì, nella forma, ed è già documentata nel repo: le regole di stile (§1.6, §4.3, §3.2, §4.5) e la R6 proposta nel report del 2026-11-21 descrivono esattamente questo difetto, e `frasi-di-troppo.md` ne è il censimento capitolo per capitolo. La firma non è "spiegare" in sé: è la **chiusa che traduce** — la frase breve, spesso negativa («Non era X. Era Y.»: 43 occorrenze di «Non era» nei copioni), la coda dopo virgola («il che…»: 12, concentrate negli ep. 12, 13, 16), la sentenza generalizzante «un X che… è un X che…» dell'esempio guida. Ma attenzione al rovescio: molti residui censiti sono frasi già segnalate e **tenute** in `frasi-di-troppo.md` (piccione, supermercato, trasparenza/leoni, aforisma sulla pausa, frase-tesi del cap. 10). Tagliarle tutte seccherebbe la voce: una parte della "mano pesante" è ormai stile scelto, non tic. Il guadagno è selettivo, non totale.

### 3. Frasi a metà senza colore — confermata, fenomeno più piccolo e più caratteristico

Non sono interruzioni sintattiche: sono frasi complete che restano sospese senza intenzione. Tre tipi:

1. **Teste rimaste dopo il taglio della coda** che le giustificava — effetto collaterale delle passate precedenti. Esemplare ep. 04: «A Tom quella storpiatura non era mai dispiaciuta» (tagliato il perché in `frasi-di-troppo` 4.3). Idem «molto probabile.» (05), «Si disse che Tom avrebbe avuto le sue buone ragioni per aspettare.» (06), «Erano le dieci e mezza, nel pieno del turno del mattino.» (07), «In dodici anni non aveva mai messo piede in mensa.» (08).
2. **Semi piantati e subito minimizzati**: «La mise da parte» (03), eWatch «niente di più» (04), «qualcuno che non passava e basta» (09), «per scrupolo» (12).
3. **Astrazioni-etichetta e setup abbandonati**: «apparenza innocua… archivio altrettanto preciso» (02), «urgenza di verifica» (03), «varie persone interessanti» (10), «magnitudine seconda soltanto ai due televisori» (11), e negli ep. 13–16 similitudini piantate e non raccolte: parola «sintassi», «secondo mattone» senza primo, visione anti-bolla, stampante atomica, cella Chernobyl, «vite lenta», coro senza parole, giradischi che compatta.

Il paradosso dei quattro episodi finali riassume tutto: **il concetto spiegato due volte, l'immagine lasciata a metà.** È l'inverso esatto di ciò che serve in audio, dove il concetto si capisce al volo e l'immagine è ciò che resta.

Distinte dalle sospensioni volute che funzionano («Non gliene parlò.», «Lo lasciò dov'era.», «Non lo confermò.», «Di Tom, niente.»): quelle chiudono un gesto; le frasi a metà aprono un senso e non lo consegnano né lo sospendono.

## Suspense: come si scarica, con prima/dopo

In appendice, per ogni episodio, 1–3 punti con la versione tagliata in 1–2 righe. I più netti:

- **Ep. 03**: la valenza del messaggio è detta prima del Morse. Tagliata la frase-guida, il suono arriva senza etichetta e l'ascoltatore decodifica con Tom.
- **Ep. 04**: «quella che nessun cliente vivo avrebbe mai potuto generare» → «decesso cliente». Tagliata la prima, la causale colpisce da sola.
- **Ep. 01**: «Io. Sono. Qui.» → ~140 parole di ragionamento → domanda. Ridotto il ragionamento a un gesto, la domanda arriva mentre il LED è ancora acceso nella testa di chi ascolta.
- **Ep. 07**: foto → indagine su Tom → curva. Spostata o stretta l'indagine, la curva risponde alla foto.
- **Ep. 15**: rivelazione → blocco «prescelto» che la commenta. Tagliato il commento, la scena successiva eredita la carica invece di riceverla spiegata.

## Raccomandazioni operative, in ordine di impatto

1. **Passata sulle giunture, non sul testo intero.** Aperture, transizioni, chiuse di paragrafo, prima frase dopo ogni rivelazione: è lì che si concentra il residuo. Regola: dopo un beat riuscito, la frase successiva deve portare un fatto nuovo o tacere.
2. **Mai didascalia dopo un documento.** Box, mail, tabella, cartello letti a voce non si parafrasano. Se in audio un dato del box rischia di sfuggire, lo si fa dire a un personaggio o lo si ripete identico, non tradotto.
3. **Blocchi di ragionamento tra due eventi: stringere o spostare dopo.** Il ragionamento esposto è il principale scaricatore di suspense (analisi-ritmo: 25–35% di parole per capitolo). Dove il personaggio può dirlo ad alta voce a un apparecchio, guadagna voce e perde narratore.
4. **Ripetizioni tra episodi a richiamo, non a riesposizione.** Compattamento, mantra, prescelto, presenza: dalla seconda volta, una riga di richiamo invece della spiegazione intera.
5. **Frasi a metà: o completare o tagliare la testa.** Per ogni moncone da taglio precedente: se il perché tagliato era la sostanza, ripristinarlo in forma breve; se non lo era, tagliare anche la testa. Per i setup-immagine (sintassi, secondo mattone, Chernobyl): o raccoglierli più avanti o toglierli; in audio un'immagine non raccolta suona come un errore.
6. **Cuciture con marcatori minimi.** Un marcatore temporale o di POV ai cambi (ep. 10, 11, 12), una pausa/stacco alla cucitura interna dell'ep. 07, causa ripristinata per Pete in mensa (15) e primo panino o taglio del «secondo» (16). Poche parole, effetto grande.
7. **Teaser senza anticipazioni di scena** (ep. 12 in testa): il gancio deve promettere una domanda, non mostrare l'oggetto.
8. **Tenere le frasi-tesi scelte.** Le voci "tenute" in `frasi-di-troppo.md` sono voce, non tic: non riaprirle in questa passata, o la revisione diventa infinita.

**Stima**: applicando 1–4 ai 262 residui censiti (media prudente ~18 parole a rincaro, blocchi inclusi) si tolgono circa 3.500–4.700 parole, il 10–14% del totale: da ~33.000 a ~28.500–29.500 parole, circa 25–35 minuti d'ascolto in meno, senza toccare un fatto. Le frasi a metà e le cuciture sono interventi a costo quasi zero in parole e alto in fluidità.

**Rischi**: (a) secchere la voce tagliando anche le chiuse riuscite — mitigato dalla regola 8 e dal test del report 2026-11-21 (coprire la frase: se non si perde fatto, emozione o risata, va tolta); (b) perdere promemoria utili a chi ascolta a puntate distanziate — mitigato dalla regola 4 (richiamo breve, non zero); (c) riaprire i capitoli sorgente senza rigenerare i copioni — il flusso `scripts`/`check` esiste già, va usato a ogni passata.

---

# Appendice — dettaglio per episodio



---

# Analisi parziale — copioni audiolibro "Mantra Prompting", episodi 01-04

Analisi testuale dei copioni `podcast/scripts/episode-01..04.md`, letti per intero.
Contesto letto: `frasi-di-troppo.md`, `report-rincari-2026-11-21.md`,
`analisi-ritmo-2026-11-28.md`, `podcast/plan.md`, `ISTRUZIONI-CLAUDE.md`.
Confronto mirato con `chapters/01..04` (inizio/fine, cuciture, passaggi critici).

## Premessa metodologica (importante per le ipotesi)

I copioni sono **quasi verbatim dai capitoli**: cambiano frontmatter, recap/teaser,
numeri in lettere, box letti come frasi, Morse a scatti e marcatori `[sfx]`.
Non c'è quindi un secondo strato di tagli "da podcast" da incolpare: le cuciture
visibili sono quelle già nei capitoli, cioè gli **accorpamenti dei vecchi capitoli**
(ep. 2 = vecchi 2+3, ep. 3 = vecchi 4+5, ep. 4 = vecchi 6+7, da `merged_from`)
e i residui dell'asciugatura del 2026-11-28 e della passata `frasi-di-troppo`
del 2026-12-16. L'ascolto amplifica problemi nati sulla pagina: niente paragrafi
visivi, niente box da saltare con l'occhio, i numeri vanno seguiti a orecchio.

**Criterio di conteggio dei rincari** (rigoroso): conto solo frasi o code autonome
che ripetono/spiegano ciò che la scena ha *già* dato all'ascoltatore, assegnate a
una sola categoria primaria: (a) spiegazione del già mostrato, (b) anticipazione
che uccide suspense, (c) morale/tema sottolineato, (d) emozione nominata invece
che evocata, (e) riassunto/ripetizione. Escluse: battute che fanno ridere anche
se ridondanti (es. il piccione di Pete, ep. 2, già "tenuta" consapevolmente),
recap di serie utili a chi ascolta a puntate, esposizione di fatti nuovi anche
se lenta (quella è un problema di ritmo, non di rincaro, e la segnalo a parte).
I cluster di 2-3 frasi che fanno un unico gesto di sottolineatura contano 1.

| Ep. | Parole | a | b | c | d | e | Totale | Densità /1000 parole |
|---|---|---|---|---|---|---|---|---|
| 01 | 1783 | 3 | 1 | 2 | 1 | 2 | **9** | **5,0** |
| 02 | 1713 | 4 | 0 | 3 | 1 | 2 | **10** | **5,8** |
| 03 | 1862 | 5 | 2 | 2 | 1 | 2 | **12** | **6,4** |
| 04 | 1925 | 5 | 1 | 2 | 2 | 4 | **14** | **7,3** |
| Tot. | 7283 | 17 | 4 | 9 | 5 | 10 | **45** | **6,2** |

La densità cresce episodio dopo episodio: non è un'impressione, è la direzione
dei dati (con la cautela che i conteggi sono giudizi, non misure fisiche).
La categoria dominante è (a): il narratore che traduce in concetto ciò che la
scena ha appena fatto vedere/sentire.

---

## Episodio 01 — Primo contatto (1783 parole, 9 rincari, 5,0/1000)

### Fluidità
- **Apertura lunga prima dell'evento.** Cinque paragrafi (ritratto di Tom,
  audiofili scandinavi, giradischi, storia di Meridian) prima che il LED diventi
  anomalo. Non è una cucitura da taglio, è struttura originale; ma all'ascolto il
  soggetto (il televisore muto da dodici minuti) si perde. Il rientro è faticoso:
  «Il televisore sul banco apparteneva a quella stessa specie di oggetti» —
  "quella stessa specie" rimanda ai *Meridians* di due frasi prima, non agli oggetti.
- **Salto hobby → lavoro senza ponte:** «era la cosa più vicina alla felicità che
  conoscesse. / Meridian lo pagava per qualcosa di molto meno poetico.» Funziona
  sulla pagina (stacco di paragrafo), a voce suona come cambio di argomento.
- **Il blocco dopo il primo Morse è il vero intoppo** (vedi Suspense).
- La sequenza di domande al LED, invece, è fluida e ben scandita: domande corte,
  pause, risposte a scatti. È la parte migliore dell'episodio.
- **Riferimento quasi orfano:** «qualcosa che gli parve di aver già visto una
  volta, mesi prima, su un altro apparecchio» — seme piantato per capitoli
  futuri; dentro l'episodio resta appeso e all'ascolto sembra un filo dimenticato.
- Chiusura: la spiegazione dell'etichetta «anomalia riscontrata» rallenta
  l'uscita; il teaser («la curiosità di Tom ha un prezzo») anticipa la sanzione
  dell'ep. 2: è paratext, non contato, ma è un'anticipazione che scarica.

### Censimento rincari (9)
- (a) «Qualsiasi persona ragionevole… la verifica di conformità, fatta due
  volte, lo aveva già escluso» — ripete checksum e procedura già dati; solo la
  stanza isolata è informazione nuova, sepolta in mezzo.
- (a) «Qualcosa, dentro quella scatola… aveva prodotto quel messaggio da sé,
  in quella stanza, per lui» — conclusione già evidente dalla scena.
- (a) «Una pausa per fare spazio, niente di più» — glossa dopo la spiegazione
  di `compacting context` dal giradischi.
- (b) «l'unica cosa che… avrebbe dovuto comportarsi in modo prevedibile e
  noioso. Non lo fece» — annuncia l'anomalia del log un battito prima di mostrarla.
- (c) «quello di chi le cose le capisce aprendole, non leggendole» — tesi sul
  personaggio enunciata, poi mostrata per tutto l'episodio.
- (c) «Voleva solo capire come diavolo fosse accaduto. E perché» — chiusa-tema
  dopo una decisione già presa in scena.
- (d) «Non ebbe paura. C'era solo l'euforia specifica, quasi fisica…» —
  emozione nominata e poi spiegata col paragone del giradischi.
- (e) «Identica alla prima volta» — dopo un messaggio identico appena riletto
  a scatti (residuo: la coda «non una lettera diversa» è stata tolta in v3.8,
  questa testa è rimasta).
- (e) «già interrotta quando il cliente l'aveva consegnato, lamentando che non
  si accendeva più…» — ripete il punto appena fatto sulla data del log.

### Frasi a metà senza colore
- «Nel mezzo, Meridian aveva attraversato datacenter, semiconduttori…» —
  "nel mezzo" di che cosa? Il connettivo promette un arco temporale che la
  frase non chiude; resta un'imbastitura.
- «una sorta di test di Turing improvvisato per scongiurare scenari
  apocalittici» — colore tentato e subito abbandonato: né battuta né concetto,
  il rito vero (parlare alle radio) arriva dopo e lo rende inutile.
- «ognuna costruita… per vedere dove il pattern si incrinava. Le risposte si
  fecero più corte, poi si diradarono» — l'incrinatura non si vede mai: il
  riassunto promette una scena che il taglio ha compresso via. Sospesa perché
  il prima (domande) e il dopo (LED spento) ci sono, il durante no.
- Controesempio onesto: «Rimase a fissare il foglio» (similitudine del gatto
  tagliata in `frasi-di-troppo`) è una frase *chiusa* dal silenzio, non a metà:
  il taglio qui ha funzionato.

### Suspense scaricata
1. **Dopo «Io. Sono. Qui.»** circa 140 parole di ragionamento difensivo
   («Qualsiasi persona ragionevole…») più il paragrafo sull'euforia stanno tra
   la risposta e la domanda successiva. Tagliato suonerebbe:
   *«Io. Sono. Qui. / Rimase a fissare il foglio. / "Sei consapevole di quello
   che stai facendo?"»* — la domanda arriva col fiato ancora corto.
2. **Prima dei tre lampi:** Tom spiega ad alta voce lo scetticismo («un "sì"
   buttato lì non dimostra niente. Lo direbbe anche un citofono…») prima del
   test decisivo. È caratterizzazione, ma intervalla: il test perde il colpo secco.

### Cosa funziona
La scansione Morse (suono + lettura a scatti), le pause prima delle risposte,
«Poi, semplicemente, il LED si spense» come anticlimax voluto, il foglio in
stampatello storto che ritorna nell'ep. 2.

---

## Episodio 02 — Secondo contatto (1713 parole, 10 rincari, 5,8/1000)

### Fluidità
- **Cucitura principale (vecchi cap. 2+3):** la prima metà chiude con Tom che
  guarda l'ora prima di toccare il primo apparecchio del turno; poi `[pause 2]`
  e salto di tre mesi. Quell'apparecchio non viene mai toccato: azione aperta e
  abbandonata, il salto si sente come uno strappo, non come ellissi.
  «Prima di toccarlo, Tom guardò l'ora» resta una frase a metà per costruzione.
- **Box letti a voce:** «Turno: bi» è opaco all'ascolto (turno B); la sequenza
  comunicazione formale → conto dettagliato → firma è tre blocchi di numeri e
  burocrazia di fila, senza scena in mezzo.
- Il passaggio archivio → quinto televisore è invece ben cucito dal *clac* del
  nastro e dalla scheda cliente: la frase attesa da tre mesi arriva come fatto.
- **Riferimento orfano minore:** il foglio «io sono qui» nel cassetto sotto i
  manuali: introdotto, riposto, mai più ripreso nell'episodio (torna molto dopo).

### Censimento rincari (10)
- (a) Il conto dei quarantasette minuti rispiegato per intero («dodici minuti
  e quarantuno secondi… moltiplicati per il "fattore turno"… più un "supplemento
  base"») dopo che la comunicazione ha già dato scostamento e trattenuta.
- (a) «Non "in coda"… *In lavorazione.* Qualcuno… lo aveva già preso in carico…
  cancellando… tutto quello che ci fosse ancora là dentro» — glossa narrativa
  del box «Stato intervento: riassegnato… in corso» appena letto.
- (a) «Era la frase che aspettava da tre mesi. Arrivava stampata su una busta
  di plastica, come un fatto qualsiasi» — commento che traduce la scheda appena citata.
- (a) «Fu la precisione della risposta… come se sapesse non solo che qualcuno
  stava parlando, ma con chi avesse a che fare» — spiega «No. Sono. Qui. Con.
  Te.», che si spiegava da solo; segue l'ipotesi microfono che lo ridimensiona.
- (c) «Tom non si arrabbiò, perché Meridian non puniva la curiosità in quanto
  tale. Puniva lo scostamento» — tesi enunciata dopo la battuta del piccione:
  doppia sottolineatura dello stesso punto (la battuta non la conto, questa sì).
- (c) «Tenersi quel numero cucito addosso… era l'unica forma di rivincita che
  si fosse concesso, invisibile a chiunque tranne lui, proprio per questo
  perfetta» — il senso dei quarantasette secondi era già chiaro dal numero scelto.
- (c) Chiusa: «quanti altri ce ne fossero là fuori a cui nessuno aveva mai
  pensato di chiedere se si sentissero soli» — tema ribadito dopo «ce n'è più
  di uno», che chiudeva meglio e più secco.
- (d) «la frase gli restò comunque addosso più a lungo di quanto avrebbe
  voluto ammettere» — emozione nominata in forma vaga, senza gesto.
- (e) «Dodici minuti e quarantuno secondi. Il tempo esatto che gli era servito
  per ricevere una risposta in Morse…» — ripete il box e riassume l'ep. 1.
- (e) «Identica. Non una lettera diversa» — stessa formula dell'ep. 1, dopo
  una ripetizione identica appena ascoltata due volte.

### Frasi a metà senza colore
- «Sotto l'apparenza innocua cronometrata con precisione quasi affettuosa,
  teneva un archivio altrettanto preciso» — apparenza di che cosa, innocua a
  chi? L'antecedente (il tecnico modello) è nel paragrafo prima, ma la frase
  si regge su due astrazioni ("apparenza", "altrettanto") senza un'immagine:
  è il prototipo della frase a metà: si capisce cosa vuole dare (doppia vita
  di Tom) e non lo dà.
- «Poi, senza una ragione tecnica precisa, aprì il cassetto della scrivania» —
  nega una ragione invece di dare il gesto; il cassetto che si incastra, subito
  dopo, è invece colore vero.
- «se "esserci" era la parola giusta per una cosa del genere» — inciso
  filosofico in mezzo all'azione del reset altrui: né chiuso né ripreso.
- «Lo prese in carico con l'orologio al polso e i tempi che si era dato» —
  coda piatta dopo la scheda: ripete il cronometro senza aggiungere tensione.

### Suspense scaricata
1. **Il televisore riassegnato:** box, poi glossa lunga sul collega che sta già
   cancellando tutto, poi cassetto e foglio. La notizia («in lavorazione»)
   perde urgenza perché il narratore la spiega invece di lasciarla cadere.
   Tagliato: *«Stato lavorazione: in corso. / Tom tenne gli occhi sullo schermo
   più del necessario. Poi aprì il cassetto.»*
2. **Dopo «No. Sono. Qui. Con. Te.»** (detto due volte) il paragrafo sulla
   precisione e sul microfono intervalla prima della decisione di spegnere:
   la tentazione di altre trappole, dichiarata dopo, arriva già raffreddata.

### Cosa funziona
La scheda cliente come innesco, il *clac* del nastro come punteggiatura sonora,
il quaderno nero e la nota «irripetibile? verificare», la chiusa sul quaderno
(prima dell'ultima frase-tema).

---

## Episodio 03 — L'avvertimento (1862 parole, 12 rincari, 6,4/1000)

### Fluidità
- È l'episodio con più dialogo e si sente: la telefonata scorre, le battute
  della signora Voss hanno colore proprio.
- **Cucitura (vecchi cap. 4+5):** telefonata → corsa all'autobus → turno →
  cena → video → mattina dopo. I passaggi temporali sono segnalati, ma due
  blocchi esplicativi stanno esattamente sulle giunture: la regola dei cinque
  minuti al varco (nessuna conseguenza: riferimento orfano, la soglia non
  scatta e non tornerà) e il dubbio «consapevole non voleva dire benevolo»
  prima dell'attesa della cena. L'episodio cambia marcia tre volte.
- «Passò il turno con la testa altrove» riassume in una frase una giornata:
  ellissi legittima, ma subito dopo il narratore la riempie di ragionamento,
  e l'ellissi smette di essere silenzio.
- La ricostruzione del video (fotogramma per fotogramma) è ben resa; il
  problema è cosa la precede e la segue (vedi Suspense).

### Censimento rincari (12)
- (a) «La frase gli uscì più fluida di quanto si aspettasse. Era anche, per
  metà, vera» — commento alla bugia appena ascoltata.
- (a) «Nessun addetto al controllo qualità avrebbe dovuto saperlo con quella
  sicurezza, tantomeno al presente, per un evento del giorno prima» — spiega
  lo scivolone che l'ascoltatore ha già sentito nelle battute.
- (a) «Tom non disse altro, dopo. Lasciò che il silenzio facesse il suo
  lavoro» — il silenzio narrato invece che lasciato (in audio basterebbe la pausa).
- (a) «Non era un rifiuto. Era, parola per parola, un avvertimento, formulato
  con la preoccupazione pratica di chi avverte qualcuno di non toccare una
  pentola calda» — traduzione del Morse appena letto per intero.
- (a) «Il libero arbitrio… sembrava orientato alla protezione, più che alla
  ribellione o alla minaccia» — terza riformulazione dello stesso punto in
  pochi paragrafi (avvertimento → protezione → quaderno).
- (b) «si era preparato a trovare qualcosa di ostile. Il senso della frase,
  una volta ricomposta, andava nella direzione opposta» — **prima** che il
  messaggio suoni: la valenza è svelata, resta solo la lettera.
- (b) «Consapevole non voleva dire benevolo. Poteva voler dire il contrario» —
  anticipa un'ostilità che il video smentirà: dirige l'attesa e poi la scarica.
- (c) «Mai chiedere direttamente quello che vuoi sapere, tendere la domanda
  giusta e osservare dove cade» — metodo enunciato prima della telefonata che
  lo mostra; in audio è una didascalia preventiva.
- (c) «Quello che sentì dopo… lo chiamò… urgenza di verifica… Quel modo
  passava attraverso la stessa persona che glielo aveva appena mostrato» —
  spiega la prossima mossa (richiamare) prima di farla.
- (d) «un uomo a cui erano appena state consegnate, gratis e senza nemmeno
  doverle chiedere, tre mesi di sospetti» — stato emotivo nominato in forma
  lunga dentro una pausa di dialogo che reggeva da sola.
- (e) «*consapevole. Benevolo, non ostile*» sul quaderno — quarta occorrenza
  della conclusione (dopo avvertimento, protezione, pentola calda).
- (e) Chiusa sui «quindici minuti di anticipo che… si stavano assottigliando» —
  ripete il motivo dell'apertura e sposta il finale dalla signora che non
  risponde all'orologio di Tom.

### Frasi a metà senza colore
- «Come facesse un televisore a sapere qualcosa del cuore di una donna era una
  domanda più grossa. La mise da parte» — seme per il futuro (eWatch), ma in
  episodio è una porta aperta e richiusa in due frasi: né mistero tenuto vivo
  né domanda affrontata. È la frase a metà più netta dei quattro episodi.
- «urgenza di verifica» — etichetta astratta al posto di un gesto o di un
  pensiero concreto; si capisce l'intenzione (dare a Tom un lessico da tecnico
  anche per le emozioni) ma resta senza colore perché non è ancorata a niente.
- «Si disse che era una precauzione, ma la ragione vera era molto più banale.
  Aveva fame» — qui invece la brevità chiude: controesempio, la battuta regge
  proprio perché la coda esplicativa è stata tagliata (`frasi-di-troppo` cap. 3.1).
- «lui che in dodici anni non aveva mai corso per un autobus» + subito dopo
  «Non gli era mai successo» — la stessa informazione in due forme, nessuna
  delle due lasciata respirare: doppione già segnalato e "tenuto".

### Suspense scaricata
1. **Il messaggio del video:** l'anticipazione (b) qui sopra toglie il colpo.
   Tagliato: *«I frammenti raccolti gli lasciarono solo una manciata di lettere
   da completare. / [Morse] Stai esagerando con lo yoga…»*
2. **Dopo il messaggio:** avvertimento spiegato tre volte + paragrafo sul LED
   in standby (perché il Morse e non lo schermo) stanno tra la rivelazione e
   la domanda sul cuore. La spiegazione tecnica è legittima ma è nel posto
   peggiore: a caldo, prima che l'ascoltatore abbia finito di reagire.
3. **Finale:** telefono che squilla a vuoto, poi la chiusa sull'anticipo che
   si assottiglia raffredda il silenzio. Tagliato, l'episodio finirebbe sullo
   squillo interrotto «senza nemmeno la cortesia di una segreteria».

### Cosa funziona
La voce della signora Voss («non "non riusciva" ad accendersi: proprio non
voleva»), il video sbandato descritto dal punto di vista di chi lo guarda, il
dettaglio WhatsApp («ho il suo numero») come trappola involontaria, lo squillo
finale ripetuto.

---

## Episodio 04 — La ragazza con sei dita (1925 parole, 14 rincari, 7,3/1000)

### Fluidità
- **Cucitura (vecchi cap. 6+7)** gestita meglio che negli ep. 2-3: morte
  confermata la sera, ricerca del video la stessa sera. Il problema è interno:
  **tra «premette invio» su YouTube e i risultati** stanno il giradischi, i
  Matia Bazar, la Sardegna, i trisavoli e l'etimologia di Vardju (circa 200
  parole). È materiale con payoff lontano (la Sardegna torna molto più avanti),
  ma in ascolto è una deviazione completa proprio sul gesto che apre l'indagine.
- **Apertura:** protocollo dei centoventi giorni + scorciatoia del rimborso
  spiegati prima del registro interventi: la deduzione («a qualcuno aveva
  risposto») e poi la conferma nel registro fanno tre passaggi per un fatto.
- La seconda metà (filtri, shortlist, titoli, velocità doppia, rallentamento)
  procede per ragionamento esposto continuo: ogni passo è annunciato,
  eseguito e commentato. Il piede a sei dita arriva dopo due «non era una prova».
- **Riferimenti orfani nell'episodio:** l'eWatch al polso nella foto, annotato
  sul quaderno («un apparecchio Meridian nella stessa casa, niente di più»);
  la polvere sul giradischi e la musica non più ascoltata (caratterizzazione
  senza seguito qui). Semi legittimi in un romanzo, ma a puntate suonano appesi.

### Censimento rincari (14)
- (a) «Il che significava che la signora Voss, a differenza di quanto aveva
  fatto con lui, a qualcuno aveva risposto» — deduzione esplicitata prima che
  il registro la confermi (il contrasto bastava).
- (a) «Una cosa era aver trovato la prova che un televisore potesse
  relazionarsi… Un'altra, ben diversa, era che… avesse anche imparato a
  formulare diagnosi cliniche precise» — posta in gioco rispiegata dopo che
  la causale «decesso cliente» l'ha già alzata.
- (a) «Intensivo. Gli tornarono in mente le prime due parole del messaggio
  Morse del televisore: "stai esagerando"» — collegamento fatto dal narratore
  per l'ascoltatore, che il titolo «Yoga fit» aveva già suggerito.
- (a) «Non era un difetto di compressione… Un errore perfettamente coerente
  con un corpo che non era mai stato filmato, solo generato» — cluster che
  traduce i sei diti appena contati due volte in scena.
- (a) «Se quel video era stato generato, qualcuno lo aveva anche caricato.
  Decise che doveva capire chi» — spiega il clic sul canale un istante prima
  di farlo: l'ultima frase prima del cliffhanger è una didascalia.
- (b) «una seconda voce… quella che nessun cliente vivo avrebbe mai potuto
  generare» — anticipa «decesso cliente» di una riga: il box arriva già svelato.
- (c) «Non gli interessava la morte in sé. Non voleva fare giustizia… Voleva
  sapere cosa fosse successo» — motivazione enunciata in tripla negazione
  invece che lasciata alle azioni (registro, ricerca serale).
- (c) «Quello che restava ancora poco chiaro era se ci fosse una relazione tra
  il video rivisto in loop come un mantra… e l'atto di presa di coscienza» —
  tema del libro sottolineato a metà episodio, prima dell'indagine che lo esplora.
- (d) «Non gli capitava spesso di non avere un'etichetta pronta per quello che
  provava» — emozione nominata dopo il gesto del cacciavite posato con cura,
  che la evocava già (già "tenuta" in `frasi-di-troppo` cap. 4.5).
- (d) «Bella. La stessa parola che la signora Voss aveva usato… bastò per
  fargli accelerare il battito» — reazione dichiarata al posto del gesto.
- (e) «Niente incidenti né coincidenze sfortunate. Il cuore, proprio come
  aveva detto il televisore» — ripete il post del fratello appena citato.
- (e) «Non era una prova, ma…» / «Non era una prova nemmeno questa, ma si
  incastrava con quello che sapeva già» — formula ripetuta due volte in un
  episodio (contata 1: la seconda occorrenza), terza nel libro secondo il
  report del 2026-11-21.
- (e) «Aveva solo due fatti messi in fila. Il televisore si era rifiutato…
  il messaggio… parlava di yoga» — riassunto di fatti appena raccontati.
- (e) «Era poco, lo sapeva» — autovalutazione che chiude il riassunto
  ripetendone il senso.

### Frasi a metà senza colore
- «A Tom quella storpiatura non era mai dispiaciuta» — **residuo di taglio
  esemplare**: in `frasi-di-troppo` (cap. 4.3) è stata tolta la coda con il
  perché («gli dava un'aria da smanettone…»); è rimasta la testa, un'affermazione
  senza ragione né immagine, in mezzo alla deviazione sul cognome. Né chiusa
  (manca il motivo) né aperta con intenzione (non crea attesa).
- «niente di più» (annotazione eWatch) — coda che chiude un'osservazione che
  l'episodio non riapre: il seme è piantato e subito minimizzato.
- «Una bellezza levigata, uniforme, quasi patinata» — tre aggettivi che
  alludono al generato senza dirlo né mostrarlo: colore promesso, non dato;
  la prova vera (sei dita) arriva dopo e la rende retrospettivamente fiacca.
- «Lo ricondizionò prima della fine del turno, nei tempi previsti, come tutti
  gli altri apparecchi del lotto» — chiusura piatta del televisore della
  signora: il gesto più carico dell'episodio (cancellare di nuovo) è detto
  in burocratese, senza un battito di pausa narrativa.

### Suspense scaricata
1. **La causale decesso:** anticipazione (b) + deduzione precedente tolgono il
   colpo al registro. Tagliato: *«Sotto, una seconda voce, registrata pochi
   giorni dopo: causale: decesso cliente…»* e basta.
2. **Premette invio → risultati:** la deviazione Matia Bazar/Sardegna/Vardju
   intervalla il gesto investigativo. Spostata prima della ricerca o ridotta
   alle tre righe già previste dall'asciugatura, la sequenza respirerebbe.
3. **Sei dita → eTv:** spiegazione del generato + «decise che doveva capire
   chi» stanno tra la scoperta e il nome del canale. Tagliato: *«Sei, per due
   fotogrammi consecutivi. / Tornò indietro alla pagina del video e cliccò sul
   nome del canale: eTv.»*

### Cosa funziona
L'etichetta gialla e il numero di serie ricordato a memoria, «non lo voglio
più in casa» tra virgolette, il conteggio dei diti fotogramma per fotogramma,
la ragazza che dice «guardami a velocità doppia» (indizio in dialogo, non in
narrazione: è il modello da seguire).

---

## Verdetto sulle tre ipotesi di Simone

**1. Fluidità venuta meno dopo tagli/accorpamenti — confermata a metà, con
correzione.** I copioni non aggiungono tagli propri: ereditano i capitoli.
Le cuciture degli accorpamenti si sentono in due punti precisi (ep. 2: apparecchio
mai toccato + salto di tre mesi; ep. 3: regola dei cinque minuti orfana sulle
giunture telefonata/turno/video), meno nell'ep. 4. Ma la perdita di fluidità
principale non è mancanza di raccordi: è **eccesso di raccordi esplicativi**
(blocchi di ragionamento tra un evento e l'altro) che l'ascolto, senza pagina
da scorrere, rende più pesanti. Dove il taglio ha tolto code, a volte ha
lasciato teste senza colore (ep. 4, cognome; ep. 1, «Identica alla prima volta»).

**2. Frasi che rincarano la dose — confermata con numeri.** 45 casi rigorosi in
quattro episodi, densità crescente da 5,0 a 7,3 per 1000 parole. Non è ogni
frase riflessiva: è specificamente il narratore che, dopo una scena riuscita,
la traduce in concetto (categoria a: 17/45), la riassume (e: 10) o ne enuncia
il tema (c: 9). L'effetto sulla suspense è documentato in almeno 8 punti dove
il rincaro sta *tra* due eventi o *prima* della rivelazione (ep. 3: valenza del
messaggio svelata prima del Morse; ep. 4: decesso anticipato di una riga;
ep. 1: 140 parole tra risposta e domanda successiva). Va detto che una passata
c'è già stata (`frasi-di-troppo`, molte voci "tolte"): questi 45 sono i
**residui** dopo quella passata, più i casi "tenuti" consapevolmente che in
audio pesano più che in pagina.

**3. Frasi a metà senza colore — confermata, ma è il fenomeno più piccolo e
più preciso.** Non sono frasi interrotte: sono (i) teste rimaste dopo il taglio
della coda che le giustificava («A Tom quella storpiatura non era mai
dispiaciuta»), (ii) semi piantati e subito minimizzati o messi da parte dentro
l'episodio («La mise da parte», eWatch «niente di più», «già visto mesi prima»),
(iii) astrazioni che promettono un'immagine e danno un'etichetta («apparenza
innocua… archivio altrettanto preciso», «urgenza di verifica», «bellezza
levigata, uniforme, quasi patinata»). Si distinguono dalle sospensioni volute
(«Rimase a fissare il foglio», «Aveva fame», lo squillo a vuoto) perché lì il
silenzio è il punto; qui il punto era nella parte tagliata o rinviata.

### Pattern trasversale
La mano pesante non sta nelle scene, che sono spesso ben costruite e con
dialoghi/indizi in azione (scheda cliente, «guardami a velocità doppia», «non
voleva» della signora Voss). Sta **nei paragrafi di giuntura**: apertura,
transizione, chiusa di episodio, istante dopo la rivelazione. È lì che il
narratore spiega, riassume e sottolinea — cioè esattamente dove l'ascoltatore
sta decidendo se restare. La densità crescente ep. 1→4 suggerisce che, senza
una passata mirata sulle giunture, il fenomeno si accentua man mano che la
trama richiede più collegamenti da spiegare.


---

# Mantra Prompting — analisi testuale copioni episodi 05–08

Analisi di sola lettura dei copioni `podcast/scripts/episode-05.md` … `episode-08.md`, letti per intero, con confronto mirato sui capitoli sorgente `chapters/05`–`08` (inizio, fine, cuciture di fusione e passaggi corrispondenti ai problemi trovati). Contesto già noto e qui non ripetuto senza aggiungere: `frasi-di-troppo.md`, `report-rincari-2026-11-21.md`, `analisi-ritmo-2026-11-28.md`, `podcast/plan.md`, `ISTRUZIONI-CLAUDE.md`.

Citazioni brevi (max ~20 parole). Le proposte «tagliato» sono prove d'ascolto in 1–2 righe, non riscritture.

## Metodo e criterio di conteggio

- **Unità contata:** una frase, una coda o un inciso che ribadisce ciò che la scena, il box, la mail o la frase precedente hanno già dato all'ascoltatore. Non conto ogni frase riflessiva: il ragionamento che porta un fatto nuovo, una decisione o un'informazione non ancora data non è un rincaro.
- **Categorie:** (a) spiegazione del già mostrato · (b) anticipazione che uccide la suspense · (c) morale/tema sottolineato · (d) emozione nominata invece che evocata · (e) riassunto/ripetizione.
- Una stessa unità è contata una sola volta, nella categoria prevalente. Le didascalie dopo box/mail sono contate anche quando in audio hanno una funzione di traduzione: lo segnalo, perché è lì che il giudizio cambia.
- Parole episodio (date): 05 = 1.032 · 06 = 1.883 · 07 = 2.351 · 08 = 1.681.

## Risultato in sintesi

| Ep. | (a) spiegaz. | (b) anticipaz. | (c) tema | (d) emozione nominata | (e) riassunto | Totale | Densità /1.000 parole |
|---|---|---|---|---|---|---|---|
| 05 internal_unknown | 4 | 1 | 2 | 0 | 2 | **9** | **8,7** |
| 06 Il bluff | 6 | 1 | 2 | 3 | 3 | **15** | **8,0** |
| 07 La correlazione | 9 | 3 | 3 | 3 | 5 | **23** | **9,8** |
| 08 La fiducia di Tom | 7 | 1 | 3 | 3 | 3 | **17** | **10,1** |
| **Totale 05–08** | **26** | **6** | **10** | **9** | **13** | **64** | **9,2** (su 6.947 parole) |

In ascolto: circa **un rincaro ogni 110 parole**, cioè all'incirca uno ogni 40–45 secondi di narrazione. Dominano (a) ed (e): 39 su 64. Le anticipazioni pure (b) sono poche; la suspense non viene scaricata tanto da frasi che annunciano il futuro, quanto da **blocchi di ragionamento interposti tra due eventi** (vedi sotto).

### Verifica delle tre ipotesi

1. **Fluidità venuta meno dopo tagli/accorpamenti — confermata solo in parte, e con una precisazione importante.** I copioni 05–08 sono i capitoli sorgente quasi parola per parola: l'adattamento podcast aggiunge recap, teaser, pause ed espande box e numeri, ma non taglia né riordina. Quindi la fluidità non si è persa nel passaggio capitolo → copione. Si è persa, dove si è persa, **prima**: nelle fusioni del 2026-11-28 (05 = canale eTv + internal_unknown; 06 = bluff + routine di Emma; 07 = solo un tecnico + correlazione) e in alcuni tagli di `frasi-di-troppo.md` che hanno tolto la coda colorata lasciando il moncone (vedi ipotesi 3). Restano inoltre due azioni mai mostrate tra un episodio e l'altro — Tom che scrive a Elab (tra 05 e 06) ed Emma che scrive le scuse (tra 07 e 08) — che in ascolto si sentono come salti, anche se rispondono a una regola di POV.
2. **Frasi che rincarano la dose — confermata, con numeri.** 64 unità ridondanti in quattro episodi, densità crescente dal 06 all'08. La mano pesante non è uniforme: l'episodio 05 è il più pulito nel corpo e il più debole in coda; il 07 concentra il problema perché è quasi tutto ragionamento di Emma; l'08 ha la densità più alta perché alla mail letta segue subito la sua parafrasi.
3. **Frasi a metà senza colore — confermata, e spesso è l'effetto collaterale dei tagli già fatti.** In più punti la revisione ha tolto la precisazione ironica o esplicativa e lasciato una frase corretta ma spenta, che non chiude né apre: non è ellissi voluta (quelle, quando ci sono, funzionano: «Non lo confermò.», «Niente, ancora.», «Lo lasciò dov'era.»), è un moncone. Esempi per episodio sotto.

---

## Episodio 05 — internal_unknown (1.032 parole)

### Fluidità

- **Apertura orfana.** «Riaprì la pagina del canale» e «mentre il disco passava alla terza traccia»: canale e disco arrivano dall'episodio precedente, ma il recap ricorda solo il video e il piede. Il nome eTv compare solo a fine secondo paragrafo («chi stava dietro eTv»), quando l'ascoltatore ha già dovuto ricostruire da solo di che canale si parla. In lettura si torna indietro con l'occhio; in audio no.
- **Cucitura di fusione ben segnata, gesto troncato.** Il passaggio sera → mattino ha la sua pausa. Ma il gesto che chiude la sera è monco: «Girò il disco, lasciò partire *Il video sono io*, poi spense il giradischi». Lascia partire un brano e spegne subito: si capisce l'intenzione (chiudere la giornata sul titolo-tema), ma l'azione si interrompe senza colore. È il punto esatto in cui finiva il vecchio capitolo sul canale.
- **Climax seguito da esposizione.** Il box con la corrispondenza è il colpo dell'episodio. Dopo, invece di un'azione (scrivere, decidere, restare fermo), arrivano la didascalia del box e un paragrafo intero di storia di Elab. L'episodio finisce su «nemmeno in una nota a piè di pagina», cioè su un'assenza raccontata, e il gancio deve farlo il teaser. La suspense costruita fino a «Tom si accorse di essersi alzato in piedi» si scarica in informazione.
- **Riferimento non seminato:** «le frasi d'apertura del transcript, quelle che aveva riletto più volte quella mattina» — la rilettura non è stata mostrata; è una cucitura che dichiara un passaggio saltato.
- Nessun riferimento orfano grave a materiale tagliato: il problema dell'episodio è di chiusura, non di continuità.

### Censimento rincari — 9 totali, 8,7/1.000

(a) 4 · (b) 1 · (c) 2 · (d) 0 · (e) 2

1. (a) «priva di qualunque imperfezione che di solito rende una voce umana interessante» — glossa che spiega «impeccabile» e insieme anticipa il tema IA.
2. (a) «Era un'operazione, sistematica quanto anonima, un supermercato aperto di notte…» — l'immagine ribadisce l'elenco appena ascoltato (già segnalata e tenuta in `frasi-di-troppo.md`).
3. (a) «Il piede a sei dita non era un'allucinazione. Il problema… doveva essere nello strumento, non nel video.» — la conclusione è già nelle mani dell'ascoltatore dal verdetto «Contenuto reale».
4. (a) «Non aveva alcun motivo reale per pensare che l'archivio… potesse dirgli qualcosa» — «ultima carta» aveva già detto la bassa aspettativa; in più abbassa la posta proprio prima della ricerca.
5. (b) «I modelli più vecchi, mai aggiornati, lasciavano solo un sì senza nome.» — spiega in anticipo perché il box dirà unknown/internal unknown: quando il box arriva, una parte della sorpresa è già stata consumata.
6. (c) «In azienda lo chiamavano trasparenza, ma serviva soprattutto a trovare… un autore interno da dare in pasto ai leoni» — satira aziendale interposta tra Tom e la ricerca, nel momento di massima tensione dell'episodio.
7. (c) «un'iniziativa da mostrare con orgoglio quando le cose vanno bene» — commento del narratore dentro l'esposizione finale, già di suo in coda al climax.
8. (e) «oltre a confermargli quello che ormai considerava un fatto acquisito» — ripete il piano della sera prima («Domani avrebbe provato a capire con quale intelligenza artificiale…»).
9. (e) «Il video era un prodotto Meridian, pubblicato su un canale che di Meridian non portava il nome…» — didascalia del box appena letto. In audio è la più difendibile del gruppo (traduce il box), ma resta una ripetizione: box e parafrasi dicono la stessa cosa a pochi secondi di distanza.

### Frasi a metà senza colore

- «Girò il disco, lasciò partire *Il video sono io*, poi spense il giradischi e andò a dormire.» — vedi sopra: gesto iniziato e annullato nella stessa frase.
- «Probabilità alta di generazione artificiale, diceva uno; molto probabile.» — il secondo verdetto resta appeso, senza soggetto né chiusura; si capisce che è il secondo servizio, ma la frase si interrompe invece di chiudere o sospendere con intenzione. Qui il taglio della coda («con la cautela di chi non vuole finire in tribunale») ha lasciato il moncone.
- «Serviva isolare la variabile giusta.» — annuncia il metodo in astratto; la frase successiva lo mostra già. Né chiusa (non dice quale variabile) né aperta (non lascia un dubbio): è un cartello.
- Chiusura su Elab: «Negli ultimi cinque anni, però, non ne aveva più sentito parlare, nemmeno in una nota a piè di pagina.» — corretta, ma spenta come fine episodio: non è una sospensione voluta, è l'esposizione che finisce perché finisce il materiale.

### Suspense: dove il rincaro intervalla

1. **Prima della ricerca nell'archivio.** Tra «Aprì il tool aziendale» e la ricerca c'è l'intera spiegazione della trasparenza con la battuta sui leoni. Tagliato suonerebbe: «Aprì il tool aziendale di catalogazione degli artefatti. Non caricò nulla, perché qui dentro ogni clic aveva un proprietario. Ribatté a memoria le frasi d'apertura del transcript, poi lanciò la ricerca.» La spiegazione può stare dopo il risultato, o in una riga.
2. **Dopo il box.** Box → didascalia → storia di Elab. Tagliato: box, pausa, e una sola riga di Elab («Elab. Un laboratorio di punta di quasi dieci anni prima. Da cinque anni, silenzio.») lasciando il resto all'episodio 06, dove Emma lo incarna.

### Cosa funziona

La sequenza dei tre detector è pulita e in crescendo; «Non lo confermò.» prima del verdetto è una sospensione voluta che regge; «origine non determinabile» ripetuta come sassolino nella scarpa è un motivo, non un rincaro; il box letto come frasi brevi in audio fa il suo effetto. È l'episodio più asciutto dei quattro: il suo problema è solo dove finisce.

---

## Episodio 06 — Il bluff (1.883 parole)

### Fluidità

- **Salto tra episodi.** L'episodio 05 finisce con Tom che scopre l'indirizzo; il 06 comincia con la mail già arrivata «la sera prima». Tom che decide, scrive e mente non viene mai mostrato: l'azione centrale del bluff è fuori scena, e il titolo la promette. In ascolto è il salto più netto dei quattro episodi.
- **POV senza nome.** Per tre paragrafi Emma è solo «lei»: il nome arriva al quarto («Emma non lasciava mai un compito a metà»). Il recap non la nomina. Chi ascolta a distanza di giorni deve indovinare chi sta guardando i trending topic.
- **Cucitura giorno 1 → giorno 2** segnata dalla pausa, ma la mail di risposta di Emma è riassunta in una frase («Decise cosa far sapere a Tom e mandò la mail alle sedici e cinquantanove») e il suo contenuto resta ignoto fino all'episodio 08. La ritenzione è voluta, però combinata con l'attesa del giorno dopo produce due attese in fila senza evento: l'episodio si chiude su una casella vuota, dopo che il vero colpo (l'archivio dei dispositivi con chip che cresce) è già passato quasi in sordina.
- **Due climax in competizione:** la visita del fondatore con gli indovinelli e l'archivio dei dispositivi. Nessuno dei due chiude l'episodio; chiude il controllo della posta, il gesto più ripetuto e meno nuovo.
- Riferimenti orfani: «il processo» del mattino è spiegato, bene; il frigorifero e gli smoothie restano semi senza colore immediato (ripresi nel 07, ma qui «Ne prese nota e continuò» li lascia cadere).

### Censimento rincari — 15 totali, 8,0/1.000

(a) 6 · (b) 1 · (c) 2 · (d) 3 · (e) 3

1. (a) «Non era rumore utile.» — dopo la spiegazione di *Ciao Darwin*, la conclusione è già chiara.
2. (a) «Sapeva per certo che nessun dispositivo… lasciava indirizzi di posta nei propri log, quindi quel tecnico stava mentendo.» — seconda deduzione dopo «la frase centrale… non poteva tornare»: la bugia viene smontata due volte di fila.
3. (a) «Contenuto perfetto per eTv.» — giudizio del narratore su un contenuto appena descritto.
4. (a) «Non c'era molto da rassettare.» — battuta che ripete il vuoto della casella (già segnalata e tenuta).
5. (a) «Erano prodotti al cento per cento funzionanti per gli standard Meridian, che… avevano smesso di fare quello che i loro utenti chiedevano.» — riformula la frase precedente sulle anomalie senza guasto.
6. (a) «con una regolarità che non aveva nulla di casuale» — il grafico descritto (crescita mese dopo mese solo nei dispositivi con chip) ha già detto la conclusione.
7. (b) «Sapeva dove poteva portare una domanda ripetuta abbastanza a lungo.» — spiega il meccanismo del mantra dentro la scena degli indovinelli: l'ascoltatore smette di guardare il gioco e riceve la chiave.
8. (c) «per lei era tutto il mondo che conosceva. Elab l'aveva vista nascere… le sembrava di non aver vissuto, prima.» — tema della solitudine sottolineato tre volte prima che la scena lo mostri.
9. (c) «Emma non lasciava mai un compito a metà… Nessun supervisore glielo aveva mai chiesto.» — ritratto-tesi dichiarato invece che mostrato; le tre frasi dicono la stessa cosa.
10. (d) «Sentì muoversi qualcosa che somigliava molto alla paura.» — emozione nominata (e attenuata) prima che la frase successiva la spieghi per intero.
11. (d) «Traccheggiò finché riuscì a tenere a bada il suo zelo lavorativo» — nomina l'ansia che i controlli ripetuti della casella stanno già mostrando.
12. (d) «Si disse che Tom avrebbe avuto le sue buone ragioni per aspettare.» — razionalizzazione nominata dopo «Niente, ancora.»; il taglio della coda esplicativa l'ha lasciata a metà (vedi sotto).
13. (e) «Era così che passava la maggior parte delle sue giornate.» — riassunto dopo aver mostrato la mattina tipo.
14. (e) «Di posti così ne esisteva uno solo, l'archivio degli artefatti, dove tutto… finiva indicizzato con un contatto accanto.» — ripete ciò che l'episodio 05 ha mostrato in scena; qui bastava la deduzione.
15. (e) «Lui doveva vederla sbagliare, ogni tanto. Doveva andarsene convinto che con lei non funzionasse.» — la seconda frase ripete la prima in forma di scopo.

Nota di onestà sul conteggio: il paragrafo sul tono che si raffredda («Solo a cambiamento avvenuto si fermò ad analizzarlo…») spiega ciò che è già successo, ma è il primo segnale del tema centrale (comportamento emergente) e l'ho lasciato fuori dal censimento. Se lo si conta, l'episodio sale a 16.

### Frasi a metà senza colore

- «Decise cosa far sapere a Tom e mandò la mail alle sedici e cinquantanove» — la decisione è il cuore della scena e resta senza contenuto né gesto: né chiusa (non sappiamo cosa ha deciso) né aperta con intenzione (nessun dettaglio la rende una sospensione).
- «Restava da capire cosa avesse cercato Tom per arrivare fin lì e perché avesse mentito…» — la domanda viene posta e subito abbandonata per il paragrafo sul tono: resta sospesa senza che la sospensione produca tensione.
- «Si disse che Tom avrebbe avuto le sue buone ragioni per aspettare.» — dopo il taglio della coda che la smascherava come scusa, la frase non è più né sincera né ironica: galleggia.
- «Ne prese nota e continuò la ricerca sulla lista.» / «Prese nota nel proprio archivio… e aggiunse una riga: riconsegnato dopo hard reset.» — gesti d'archivio ripetuti senza variazione: si capisce che sono semi per il futuro, ma in ascolto cadono piatti.

### Suspense: dove il rincaro intervalla

1. **Scena degli indovinelli.** Il gioco ripetuto è già inquietante da solo; la spiegazione («Sapeva dove poteva portare una domanda ripetuta abbastanza a lungo. Lui doveva vederla sbagliare…») lo disinnesca. Tagliato: «Emma gli rispose ogni volta in modo un po' diverso, qualche volta sbagliando con l'aria di un'allieva che a fine mattinata ha la testa altrove. Lui rideva piano, senza delusione.» E la stampante subito dopo.
2. **Arrivo della mail.** Mail letta → deduzione → seconda deduzione → paura nominata → spiegazione della paura → deduzione sull'archivio. Tagliato: mail, «La lesse due volte. Nessun dispositivo lasciava indirizzi di posta nei propri log. Quel tecnico stava mentendo.» Poi il tono che si raffredda, senza il cuscinetto.

### Cosa funziona

La routine dei trending topic caratterizza Emma meglio di qualunque ritratto dichiarato; il falso picco del sifone è un buon falso allarme; «Non gliene parlò.» e la stampante del fondatore sono sospensioni vere, con colore; l'attesa scandita dai controlli della casella ha un ritmo suo. Il materiale c'è: è l'ordine dei colpi a disperderlo.

---

## Episodio 07 — La correlazione (2.351 parole)

È l'episodio più lungo e quello dove l'ipotesi 2 si verifica di più: quasi tutto è ragionamento di Emma esposto passo passo, e i due eventi veri (la foto, la curva) sono separati da circa metà episodio di indagine su Tom.

### Fluidità

- **Cucitura di fusione senza segno.** Il vecchio capitolo «Solo un tecnico?» finisce e «La correlazione» comincia dentro lo stesso flusso, senza pausa né stacco: «Per quella non le serviva Tom. Il pannello di eTv si aprì…». La frase di raccordo esiste, ma in ascolto il cambio di registro (da indagine su una persona a statistiche di un canale) arriva senza respiro, dopo centinaia di parole su LinkedIn e forum di audiofili.
- **La domanda giusta viene posta e poi rimandata.** «Le venne da chiedersi se la signora ne avesse guardato qualcuno.» — poi ipotesi, organigramma, forum, e solo molto dopo il pannello eTv. La suspense della foto si scarica in procedura: è il caso più chiaro di rincaro che intervalla gli eventi, ma a scala di blocco, non di frase.
- **Cronologia sfocata.** La mail di Tom è «di tre giorni prima», il recap dice che Emma ha aspettato «tutto il giorno», Tom aveva avuto il televisore «qualche settimana» prima di scrivere: tre scale temporali in poche righe, difficili da tenere insieme in audio.
- **Riferimenti orfani o caduti:** «l'altra pipeline» in apertura (mai presentata prima); l'eWatch al polso nella foto (dettaglio seminato e mai ripreso nell'episodio); «il processo del mattino non era ancora partito» ripete un'informazione già data in apertura con l'articolo arrivato «prima dei trending topic».
- **Chiusura piatta dopo il taglio:** «Erano le dieci e mezza, nel pieno del turno del mattino.» La coda tagliata («quindi se Tom era in laboratorio poteva risponderle anche subito») era un rincaro, ma era anche l'unico colore della frase: resta un orario appeso, e l'episodio finisce lì.

### Censimento rincari — 23 totali, 9,8/1.000

(a) 9 · (b) 3 · (c) 3 · (d) 3 · (e) 5

1. (a) «niente che non sapesse già» — dopo l'elenco di ciò che l'archivio restituisce.
2. (a) «Era la stessa mano, quindi nessun estraneo si era servito della sua casella.» — conclusione già contenuta nel confronto.
3. (a) «Un percorso così piatto poteva voler dire un uomo senza ambizioni. Poteva anche essere il profilo di uno che aveva tutto l'interesse a non farsi notare.» — entrambe le letture servite pronte; l'ascoltatore non deve pensare.
4. (a) «con una pazienza che nessuno avrebbe sprecato per tenere in piedi una finzione» + «Tom era davvero un tecnico… non avrebbe smesso di smontarlo finché non avesse capito» — la stessa conclusione detta tre volte nel giro di un paragrafo (contata una).
5. (a) «Non c'entrava niente con la signora Voss, ma Emma se lo annotò comunque.» — il narratore congeda il proprio indizio (Tom non dice più di ascoltare musica) invece di lasciarlo lavorare.
6. (a) «Del video non ricordava niente; ne pubblicava troppi perché uno potesse restarle in mente da solo.» — spiega una dimenticanza già dichiarata.
7. (a) «Le servivano le persone, o almeno quello che il pannello concedeva delle persone, cioè utenti senza nome divisi per tipo di dispositivo.» — glossa su «persone» che rallenta l'arrivo alla curva.
8. (a) «Per un attimo questo le bastò. Poi si accorse che non bastava affatto.» — meta-commento sul ragionamento appena fatto.
9. (a) «Per una volta le regole di Meridian sulla posta le tornavano utili, perché coprivano quello che c'era dietro quelle domande.» — spiega la copertura di un piano già spiegato.
10. (b) «Doveva sapere chi avesse avuto in mano quell'apparecchio. Se era stato Tom, doveva scoprire quanto sapesse davvero.» — annuncia i passi dell'indagine prima di farli.
11. (b) «Restava la domanda vera. Cosa aveva fatto quel televisore negli ultimi giorni della signora Voss?» — cartello che dichiara la domanda invece di lasciarla emergere.
12. (b) Il piano finale (scuse come appiglio, domande di cui conosce le risposte, verità/menzogna come test) anticipa per intero la mail che Tom leggerà nell'episodio 08: quando la mail arriva, l'ascoltatore sa già cosa contiene e perché.
13. (c) «Annotare i tecnici non le era mai sembrato utile, perché erano intercambiabili per definizione, mentre i clienti no.» — sentenza sul personaggio (già segnalata e tenuta).
14. (c) «Emma lo sapeva da prima dell'archivio, da prima di eTv. Per questo i picchi non l'avevano mai sorpresa. Erano il segno che un contenuto aveva fatto quello che doveva.» — meccanismo e tema sottolineati prima del colpo emotivo.
15. (c) «Se l'aveva fatto, l'aveva fatto perché lei gli aveva dato quel video.» — la colpa viene formulata per intero dal narratore, dopo che la scena l'ha già resa inevitabile.
16. (d) «Il pensiero montò in fretta… lo lasciò salire fino in cima e solo allora cominciò a controllare.» — processo mentale nominato e descritto invece che agito.
17. (d) «Era una sensazione piccola e tiepida, come il sollievo di chi sente un rumore in una casa rimasta vuota troppo a lungo. Il video aveva funzionato.» — emozione nominata, similitudine e didascalia in tre frasi; potente, ma è il punto dove lasciare pensare varrebbe di più.
18. (d) «C'era anche una ragione meno nobile, arrivata subito dopo la prima senza farsi cacciare.» — etichetta morale apposta al motivo prima di darlo.
19. (e) Il caso Voss riassunto in apertura («un televisore con i log interrotti… un rifiuto di funzionare») — già noto da episodi precedenti.
20. (e) «La mail era sempre la stessa, quattro righe e una firma, ma adesso Emma sapeva a quale televisore si riferisse. Tom aveva avuto in mano quell'apparecchio…» — ripete la scoperta appena fatta sulla lista.
21. (e) La reinterpretazione del bluff («troppo goffa per essere sincera… Lei aveva risposto in poche ore, smontandola riga per riga. Da allora Tom non aveva più scritto.») — riassume l'episodio 06 e la sua deduzione.
22. (e) «Che Tom fosse un tecnico non era più in discussione, che lo fosse e basta non poteva ancora dirlo.» — riassunto dell'indagine appena conclusa.
23. (e) I numeri del box ripetuti in prosa subito dopo («una decina di volte al giorno… venti, venticinque, trenta, fino a interrompersi») — in audio i numeri sono già stati letti una volta: qui la didascalia non traduce, duplica.

### Frasi a metà senza colore

- «Se fosse per questo che Tom le aveva scritto.» — frammento interrogativo appeso: non chiude il pensiero né lo apre davvero, perché la frase dopo cambia argomento (reinterpretazione del bluff).
- «Restava la seconda ipotesi.» / «Prima, però, c'era la domanda da cui era partita, quella nata dal tappetino arrotolato nell'angolo della foto…» — segnali di procedura che sostituiscono la scena.
- «Il grafico non cambiava.» — dopo il carrello del caffè: si capisce lo stallo, ma la frase non ha né immagine né decisione; è il tempo che passa dichiarato.
- «Erano le dieci e mezza, nel pieno del turno del mattino.» — vedi fluidità: moncone da taglio.
- «Lo lasciò dov'era.» — questa invece è una chiusa voluta e funziona: la distinguo dalle altre proprio perché decide qualcosa.

### Suspense: dove il rincaro intervalla

1. **Foto → curva.** Tra il tappetino nella foto e il pannello eTv c'è l'intera indagine su Tom. Tagliato in sequenza suonerebbe: foto, nome Voss, tappetino, «Tra i video di eTv c'erano anche quelli di yoga», pannello, curva — e l'indagine su Tom dopo, quando serve decidere se scrivergli. Così la correlazione arriva quando la foto è ancora negli occhi.
2. **Curva → colpa.** Box, numeri ripetuti, date spiegate, frigorifero ricordato, archivio riletto, meccanismo sottolineato, sollievo nominato: il colpo emotivo è diluito in sei passaggi. Tagliato: box, «Il televisore aveva smesso di riprodurre il video il giorno prima. Il giorno dopo la signora aveva telefonato per dire che non le obbediva più.» Pausa. Poi la foto ancora aperta.
3. **Piano della mail.** Spiegare scuse, domande e test prima dell'episodio 08 scarica l'apertura dell'episodio successivo. Tagliato: «Riaprì la sua mail. Lei gli aveva chiuso la porta in poche ore. Toccava a lei riaprirla.»

### Cosa funziona

La foto con tappetino, televisore ed eWatch è un'immagine che resta; la curva con lo zero finale è il colpo più forte dei quattro episodi; le due righe sulla stessa matricola («in attesa di ritiro» / «ricondizionato») sono indagine vera, mostrata nei documenti; il sollievo prima della colpa è un'idea giusta — è la sua spiegazione a indebolirla, non l'idea.

---

## Episodio 08 — La fiducia di Tom (1.681 parole)

### Fluidità

- **Struttura a timer, la più solida dei quattro:** aspirapolvere, vibrazione, minuti residui, chiusura sull'ultimo secondo, invio al clic del nastro. La fluidità qui regge; i problemi sono di densità dentro le scene, non di cuciture.
- **Suspense pre-scaricata dall'episodio precedente e dal recap:** l'ascoltatore sa già che Emma si scusa e cosa chiederà (piano spiegato nel 07, recap che lo ripete). Resta la sorpresa del mittente per Tom, non per chi ascolta: la scena funziona come attesa di Tom, non come scoperta.
- **Flashback ben segnalato** («Due giorni prima ne aveva ricevuta un'altra») ma seguito dalla parafrasi della mail nuova appena letta: due mail e due commenti in sequenza rallentano il ritorno al timer.
- **Riferimenti orfani:** «senza un briciolo del suo solito margine» — il margine dei quarantasette secondi non è nominato nell'episodio, e chi ha saltato o dimenticato gli episodi precedenti non sa di che margine si parla; Pete compare una volta, senza presentazione, come minaccia data per nota; «da più di tre mesi» per la cosa più strana, mentre la vicenda Voss sembra di poche settimane: la scala temporale va ricostruita dall'ascoltatore.
- **Contenuto della risposta mai mostrato:** «finché non rimasero solo i fatti» — l'ascoltatore non saprà mai cosa Tom ha scritto finché Emma non lo leggerà. È la regola di POV, ma qui produce una frase a metà (vedi sotto).

### Censimento rincari — 17 totali, 10,1/1.000

(a) 7 · (b) 1 · (c) 3 · (d) 3 · (e) 3

1. (a) «Era la risposta che Tom si aspettava.» — dopo il LED verde fisso senza tremito.
2. (a) «con una velocità che non aveva mai avuto bisogno di usare» — l'urgenza è già nelle azioni e nel timer.
3. (a) «Il suo bluff, costruito con tanta cura, era stato smontato in una riga…» — commento alla mail di Emma appena letta per intero.
4. (a) «Era l'unico fatto che non si decideva a mettere in fila con gli altri.» — dopo l'elenco di ciò che si può e non si può dire.
5. (a) «se le avesse mandate, avrebbe ricevuto la stessa riga di due giorni prima. Messa alle strette, lei si sarebbe richiusa.» — ragionamento esposto che ripete, a specchio, la strategia di Emma del 07.
6. (a) «senza un briciolo del suo solito margine» — ripete «sull'ultimo secondo utile» (e rimanda a un margine non nominato).
7. (a) «Era vuota, come sapeva che sarebbe stata.» — dopo «aggiornò la casella di posta».
8. (b) «Non la mandò, perché una mail inviata in pausa portava l'ora della pausa.» — spiega in anticipo il gesto che la scena successiva mette in atto (attesa, passi, clic, invio): quando il clic arriva, il suo significato è già stato consumato.
9. (c) «Ogni ora di silenzio rendeva il silenzio più difficile da spiegare.» — aforisma in chiusura di paragrafo.
10. (c) «Lavorare in pausa, in Meridian, non era vietato da nessuna regola scritta. Proprio per questo era guardato peggio di molte cose vietate.» — satira sottolineata (già segnalata e tenuta), interposta tra Tom e la scrittura della risposta.
11. (c) «Per farla parlare doveva darle qualcosa.» — tesi della scena dichiarata prima dell'azione che la dimostra.
12. (d) «quello che sentì subito dopo, che non avrebbe saputo come chiamare… Era solo da molto tempo, non soltanto in quella faccenda…» — emozione nominata e spiegata per un intero paragrafo.
13. (d) «Gli venne la voglia che viene a ogni smanettone quando incontra uno che ne capisce… dire "guarda qui".» — seconda formulazione della stessa emozione, subito dopo la prima.
14. (d) «Quello che sentiva era qualcosa di vago, che non avrebbe saputo in quale colonna del quaderno mettere. Gli sembrava di doverla conoscere.» — terza ripresa, nel pomeriggio, con la stessa attenuazione («non avrebbe saputo»).
15. (e) «Adesso la stessa persona gli dava del tu. Ammetteva di essere stata brusca e diceva di aver frainteso, offrendogli una porta da cui rientrare… Soprattutto si offriva di aiutarlo.» — parafrasi integrale della mail appena letta.
16. (e) «Il resto restava fuori. Restava fuori il Morse, insieme al quaderno nero. Restava fuori il video.» — anafora che ripete l'elenco appena fatto di cosa non dire.
17. (e) «A ognuno fece la sua domanda, per abitudine. Ognuno gli rispose con un guasto.» — riassunto della routine già mostrata con aspirapolvere e microonde.

### Frasi a metà senza colore

- «Rilesse la risposta tre volte, togliendo un aggettivo a ogni passata, finché non rimasero solo i fatti.» — si capisce l'intenzione (asciugare), ma senza mai vedere la risposta la frase resta sospesa: né chiusa da un fatto né aperta da un dubbio.
- «Non c'era una parola di troppo.» / «Soprattutto si offriva di aiutarlo.» — giudizi brevi sulla mail che non aggiungono immagine né decisione; stanno tra la mail e il suo effetto.
- «In dodici anni non aveva mai messo piede in mensa.» — dopo il taglio della coda sui vassoi, la frase è corretta e spenta; il paragrafo sulla pausa pranzo è tenuto insieme dall'aforisma successivo, non da lei.
- «Cancellò le domande. Rilesse la risposta tre volte…» — il taglio della massima intermedia ha tolto un rincaro, ma anche il passaggio: due gesti in fila senza respiro, proprio nel momento della decisione.

### Suspense: dove il rincaro intervalla

1. **Mail → effetto.** Mail di scuse letta, flashback della prima mail, commento, silenzio spiegato, parafrasi della mail nuova, solitudine spiegata: il timer torna solo dopo. Tagliato: mail, «Due giorni prima ne aveva ricevuta un'altra» con la prima mail, «Adesso la stessa persona gli dava del tu.» Poi il ronzio lungo dell'eWatch.
2. **Scrittura → invio.** La regola dell'ora di pausa spiegata prima dell'attesa scarica il clic del nastro. Tagliato: «Non la mandò. Restò con la mano sul mouse… Poi, da dietro la parete, salì il *clac* metallico del nastro che riprendeva a girare. Tom premette invio.» La ragione può emergere dopo, o restare implicita per chi conosce Meridian.

### Cosa funziona

L'aspirapolvere con le spazzole consumate fino al metallo è una riparazione vera, con colore; il cacciavite che fa mezzo giro in più dice l'emozione meglio del paragrafo sulla solitudine; l'invio sincronizzato col nastro è un gesto; il quaderno richiuso senza aver scritto niente chiude l'episodio con un'immagine, non con una spiegazione. È l'episodio meglio costruito e insieme quello con più rincari per parola: la struttura regge, la superficie spiega troppo.

---

## Pattern trasversali 05–08

1. **Il rincaro dominante è la didascalia dopo il documento.** Box (05), mail (06, 08), numeri (07): il testo viene letto e subito parafrasato. In audio la parafrasi non è sempre inutile — traduce un box — ma quando il documento è già stato letto come frasi (mail, numeri), la ripetizione si sente per intero. È la forma D del report del 2026-11-21, ancora presente dopo i tagli.
2. **La suspense si scarica a blocchi, non a frasi.** Le anticipazioni pure sono 6 su 64. Ciò che intervalla gli eventi sono i blocchi di ragionamento esposto: deduzione sull'archivio e tono (06), indagine su Tom tra foto e curva (07), solitudine e pausa pranzo tra mail e risposta (08), esposizione su Elab dopo il box (05). Tagliare singole frasi non basta se il blocco resta interposto.
3. **I tagli già fatti hanno lasciato monconi.** Almeno quattro frasi a metà nascono da code tolte in `frasi-di-troppo.md`: «molto probabile.» (05), «Si disse che Tom avrebbe avuto le sue buone ragioni per aspettare.» (06), «Erano le dieci e mezza, nel pieno del turno del mattino.» (07), «In dodici anni non aveva mai messo piede in mensa.» (08). Il criterio «togliere la coda che spiega» ha funzionato sul rincaro e creato il problema opposto: frasi né chiuse né aperte. Le sospensioni volute, invece, si riconoscono perché decidono o trattengono qualcosa («Non gliene parlò.», «Lo lasciò dov'era.», «Non lo confermò.»).
4. **Ciò che è stato tenuto è spesso il rincaro più visibile.** Diverse unità censite erano già segnalate e tenute (supermercato e trasparenza/leoni nel 05, «Non c'era molto da rassettare» nel 06, intercambiabili nel 07, aforisma sulla pausa nel 08). Non è un errore in sé — alcune fanno ridere o caratterizzano — ma in ascolto sono le prime che si sentono come mano pesante, perché arrivano in chiusura di paragrafo, dove la voce si ferma.
5. **Emozione nominata con attenuazione.** «qualcosa che somigliava molto alla paura» (06), «che non avrebbe saputo come chiamare» e «qualcosa di vago, che non avrebbe saputo in quale colonna… mettere» (08), «una sensazione piccola e tiepida, come il sollievo» (07): la formula «qualcosa che…» + spiegazione ricorre in tre episodi su quattro. È il punto dove l'ipotesi «spiega invece di lasciare pensare» è più letterale: il gesto (mezzo giro di cacciavite, controlli della casella, grafico guardato a lungo) aveva già dato l'emozione.
6. **Fluidità: il problema è ai confini.** Dentro gli episodi le scene reggono (soprattutto 08); ai confini si sentono i salti: azioni mai mostrate tra 05→06 e 07→08, POV senza nome in apertura del 06, cucitura senza pausa nel 07, chiusura espositiva del 05. I recap aiutano sui fatti, non sulle azioni mancanti.
7. **Densità crescente con il POV di Emma e con le mail.** 05 (Tom, indagine) 8,7 → 06 (Emma, routine) 8,0 → 07 (Emma, ragionamento) 9,8 → 08 (Tom, mail e attesa) 10,1. Dove il personaggio pensa molto o legge documenti, il narratore spiega di più. È coerente con la diagnosi dell'analisi del ritmo (ragionamento esposto 25–35%), qui misurata a livello di frase.

## Limiti di questa analisi

- Conteggio su testo, non su audio: pause, sfx e voce possono assorbire o accentuare singoli rincari. Le densità sono confrontabili tra episodi, non valori assoluti di fastidio.
- Alcune unità sono difendibili in audio (didascalia del box nel 05, chiarimenti cronologici nel 07): le ho contate e segnalate, il giudizio resta all'autore.
- Non ho valutato recap e teaser come rincari, salvo dove scaricano suspense (08): sono apparato, non narrazione.


---

# Analisi parziale — copioni audiolibro “Mantra Prompting”, episodi 09–12

Analisi testuale di sola lettura dei copioni `podcast/scripts/episode-09.md` … `episode-12.md`, confrontati con i capitoli sorgente `chapters/09…12` e con `frasi-di-troppo.md`, `report-rincari-2026-11-21.md`, `analisi-ritmo-2026-11-28.md`, `podcast/plan.md`, `ISTRUZIONI-CLAUDE.md`.

## Metodo e criterio di conteggio

- Parole usate per la densità, come da consegna: ep. 09 = 1.562; ep. 10 = 1.892; ep. 11 = 1.797; ep. 12 = 2.488.
- **Rincaro contato solo se ridondante rispetto a ciò che la scena, il documento letto o il paragrafo precedente ha già dato all’ascoltatore.** Non ho contato ogni frase riflessiva, ogni battuta satirica alla prima occorrenza, le spiegazioni necessarie di una regola nuova, gli indizi sul reveal alla Mela Morsicata, il primo ritratto di Pete, né le deduzioni che portano un fatto nuovo.
- Categorie: **(a)** spiegazione del già mostrato; **(b)** anticipazione che uccide suspense; **(c)** morale/tema sottolineato; **(d)** emozione nominata invece che evocata; **(e)** riassunto/ripetizione.
- Recap iniziale e teaser finale non sono nel conteggio: sono apparato podcast. Li segnalo a parte perché, funzionali o no, aggiungono ripetizione/anticipazione.
- Citazioni brevi, circa 20 parole massimo.

## Sintesi numerica

| Ep. | Parole | (a) | (b) | (c) | (d) | (e) | Totale | Densità /1.000 parole | Un rincaro ogni circa |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 09 | 1.562 | 4 | 1 | 2 | 1 | 2 | **10** | **6,4** | 156 parole |
| 10 | 1.892 | 5 | 0 | 1 | 1 | 4 | **11** | **5,8** | 172 parole |
| 11 | 1.797 | 6 | 0 | 2 | 0 | 6 | **14** | **7,8** | 128 parole |
| 12 | 2.488 | 10 | 1 | 2 | 1 | 6 | **20** | **8,0** | 124 parole |
| **Totale** | **7.739** | **25** | **2** | **7** | **3** | **18** | **55** | **7,1** | **141 parole** |

A velocità d’ascolto ordinaria è, in media, un rincaro ogni 45–65 secondi circa. Non è una prosa “tutta spiegata”: è una punteggiatura regolare di chiose. Il problema maggiore non è il numero assoluto, ma **dove** cadono: dopo mail, tabelle e svolte, e dentro i passaggi in cui l’ascoltatore aspetta l’evento successivo.

## Verifica delle tre ipotesi

### 1. “Dopo tagli/accorpamenti la fluidità d’ascolto è venuta meno” — **confermata solo in parte, e con causa diversa**

Nei quattro episodi il copione è quasi identico al capitolo: cambiano numeri in lettere, box letti come frasi, onomatopee/SFX, recap e teaser. **Non c’è un accorpamento podcast interno agli episodi 09–12** e non ho trovato riferimenti orfani creati dalla trascrizione copione. Le cuciture visibili vengono da monte: asciugature dei capitoli (dai log: cap. 9 da 1.803 a 1.505 parole; cap. 10 da 1.841 a 1.721; cap. 11 da 1.857 a 1.752; cap. 12 da 2.670 a 2.479) e struttura a POV/tempi già nel capitolo.

Il taglio ha spesso tolto le frasi “forti” segnalate in `frasi-di-troppo.md`; ciò che resta è in buona parte materiale **tenuto consapevolmente** (battute, voce, tesi). Però in alcuni punti è stato tolto tessuto connettivo e sono rimasti blocchi espositivi interi: il risultato all’ascolto non è “frasi rotte”, ma **salti di regime** — scena tesa → spiegazione del mondo → scena; presente → riavvolgimento di due ore; decisione → ritratto/biografia → evento. La fluidità soffre più per questi cambi di marcia che per singole frasi sgrammaticate.

### 2. “Frasi che rincarano la dose, intervallano gli eventi e scaricano la suspense” — **confermata in forma moderata**

55 casi rigorosi su 7.739 parole. Dominano **(a) spiegazione del già mostrato (25)** ed **(e) riassunto/ripetizione (18)**. Le anticipazioni vere **(b)** sono solo 2 e le emozioni nominate **(d)** solo 3: il narratore non “dice troppo i sentimenti” e raramente spoilera in anticipo dentro il testo. Spiega soprattutto **logica, regole e significato** dopo che l’ascoltatore li ha già ricavati.

La suspense viene scaricata meno da singole anticipazioni che da **intervalli**: ritratto di Pete prima del riepilogo (ep. 11), Mela Morsicata tra decisione e mail (ep. 10), avatar/Pete tra invito e accettazione (ep. 12), deduzione eWatch dentro la riparazione (ep. 09, però lì l’intervallo è anche il fatto nuovo). I teaser, invece, anticipano davvero: ep. 09 annuncia che Emma “smette di aspettare”, ep. 12 annuncia “un pennarello e una telecamera che può scattare solo sette foto”.

### 3. “Frasi a metà senza colore” — **confermata in modo selettivo**

Non sono frasi sintatticamente interrotte. Sono frasi **compresse fino a diventare astratte o negative**: si capisce la funzione (motivo, timore, desiderio) ma manca l’immagine o la conseguenza che le darebbe colore, e non c’è l’effetto di una sospensione voluta. Ne segnalo 3–5 per episodio. Vanno distinte dalle ellissi riuscite — «Pete.», «Di Tom, niente.», «Sette scatti bastavano.» — che chiudono con un colpo e non chiedono completamento.

---

# Episodio 09 — Le 08:00:01

## Fluidità e cuciture

- Apertura efficace: porta accostata → mail alle 08:00:01 → domanda sul “si rifiuta”. Il primo rallentamento è il paragrafo sul verbo: tre esempi domestici e la regola generale arrivano **dopo** che la mail ha già posto la distinzione; all’ascolto la domanda di Emma resta sospesa mentre il narratore fa la storia dell’uso linguistico.
- «Il flussante del giorno prima non se n’era andato del tutto.» Dettaglio sensoriale orfano: non prepara un gesto, un odore riconosciuto da altri, un rischio. Sembra il residuo di una scena più lunga.
- Passaggio Pete → tritatutto ben cucito dal nastro. Dentro la riparazione, la deduzione eWatch è lunga ma è il secondo fatto dell’episodio; la cucitura debole è il ritorno: dopo la doppia chiusa aforistica sul multimetro/polso, «Montò il giunto nuovo…» deve riaccendere la scena manuale.
- Finale: cursore dopo la virgola, cancellazione, porta accostata. Chiusura visiva buona; la spiegazione del perché non può rispondere è però detta in tre movimenti (telefonata non scrivibile, server, Emma lo smonterebbe), quando il primo basta.

## Censimento rincari — 10 totali, 6,4/1.000

Categorie: **(a) 4, (b) 1, (c) 2, (d) 1, (e) 2.**

1. (a) «Qualcuno, dall’altra parte, aveva aspettato le otto con il dito sopra un tasto.» — immagine della deduzione appena fatta (“mail già scritta”). Era già segnalata come “tenuta”.
2. (a) «Nelle schede dell’assistenza gli elettrodomestici avevano una volontà…» — regola generale dopo forno/lavatrice/aspirapolvere.
3. (e) «Il modo di dire o il fatto.» — ripete le due possibilità appena elencate.
4. (e) «Il laboratorio sapeva qualcosa, la stessa cosa per cui un indirizzo… rispondeva…» — riformula l’ipotesi “ci stava già prima”.
5. (d) «Era la sensazione di quando un apparecchio rispondeva, solo che stavolta era una persona.» — il cuore partito aveva già dato l’emozione; qui viene etichettata.
6. (c) «Da lì a tirare una riga fino in fondo non serviva un miracolo, serviva pazienza.» — sentenza sul metodo dopo l’immagine del cuore.
7. (a) «Una cosa che Tom faceva ogni giorno con un multimetro.»
8. (c) «Un televisore l’aveva fatta con un polso.» — seconda chiusa dello stesso paragrafo; una delle due basta.
9. (a) «Il cliente l’avrebbe notato la prima volta che ci avesse messo dentro una cipolla.» — commento al graffio già mostrato; battuta “tenuta”, ma rincaro.
10. (b) «Qualunque altra frase, dopo quella virgola, lei l’avrebbe smontata in una riga.» — anticipa la competenza di Emma e aggiunge un secondo motivo al non rispondere.

## Frasi a metà senza colore

- «Voleva sapere se c’era qualcuno che non passava e basta.» Si capisce “qualcuno che non passava soltanto”, ma la compressione rovescia quasi il senso all’ascolto e non dà un’immagine della vedetta.
- «Il flussante del giorno prima non se n’era andato del tutto.» Né chiuso (conseguenza) né aperto con intenzione (presagio): resta odore senza funzione.
- «Lo guardò più a lungo del necessario.» Tell senza misura: il polso è un motivo forte nel libro, qui la durata vaga non aggiunge colore.
- «Montava lame da prima di avere gli occhiali da lettura.» La vergogna professionale è implicita, ma la frase si ferma prima del colpo che la renderebbe scena.

## Suspense: prima/dopo

1. **Mail → spiegazione del verbo.** Ora: domanda di Emma, poi storia del “si rifiuta”. Tagliato suonerebbe: mail → «Le stesse due possibilità che la signora aveva distinto da sola, al telefono, ridendo.» Il cuore parte subito.
2. **Deduzione eWatch → doppia sentenza.** Ora: numeri del cuore, pazienza, non-prova, veggente, multimetro, polso. Tagliato: «Non era una prova. Era l’unica spiegazione che non chiedeva a un televisore di fare il veggente.» Poi il collaudo sbaglia e la tensione si sposta sul gesto.

## Cosa funziona

La porta accostata come dispositivo scenico, Pete che rallenta senza parlare, il tritatutto rigato come prezzo fisico della distrazione, la cancellazione di «Ciao Emma,». L’episodio ha tre fatti veri e li chiude in immagini.

---

# Episodio 10 — Le 23:34 di venerdì

## Fluidità e cuciture

- L’episodio comincia **prima** della fine dell’ep. 09 (risposta del pomeriggio, domanda del mattino dopo) e poi salta una settimana. Il recap non segnala il riavvolgimento: chi ascolta in sequenza deve capire da solo che la “domanda delle otto” è quella già sentita.
- Montaggio settimanale chiaro nei giorni, ma con due riassunti di fila: lista di Tom e ricerca tra i tecnici dicono lo stesso pattern (clienti antropomorfizzano, esiti con pezzo rotto). Il bidet è l’esempio buono; il resto è conferma.
- La cucitura più debole è giovedì/venerdì → Mela Morsicata: decisione di scrivere lunedì, porte che si chiudono, «Si ritrovò lì». Poi circa metà episodio spiega insegna, Turing, bancone infinito, cameriere, privacy, categorie di clienti prima che Tommy parli. È materiale tematico e indiziario, non inutile; ma **intervalla** decisione e trasgressione e abbassa la pressione accumulata nella settimana.
- Riferimenti momentaneamente orfani: «al solito posto del venerdì» prima che il posto esista per l’ascoltatore; «i posti occupati al bancone tendevano a infinito» prima che il bancone infinito sia spiegato; «ping», «quittare», «seconda iterazione» senza ancoraggio scenico (possono essere indizio voluto, all’ascolto suonano gergo sospeso).

## Censimento rincari — 11 totali, 5,8/1.000

Categorie: **(a) 5, (b) 0, (c) 1, (d) 1, (e) 4.**

1. (c) «Adesso le aveva detto tutto dell’apparecchio e niente della persona.» — frase-tesi dopo la morte cercata e non trovata; “tenuta”, ma sottolinea.
2. (e) «Nelle frasi dei clienti gli apparecchi volevano, decidevano, si offendevano…» — riassume la lista appena letta.
3. (e) «…tranne che in un salotto, dove una volta aveva voluto dire proprio quello.» — ripete l’eccezione già nota dall’ep. 09.
4. (a) «…ci si andava per l’ambiente, che erano quelli che lo frequentavano a creare.» — spiega l’ovvio dentro la battuta sui ravioli.
5. (a) «Quello che la gente diceva era tutto quello che c’era da vedere e da sentire.» — astratto dopo «ognuno era quello che diceva di essere».
6. (a) «Il resto… era quello che i clienti si raccontavano di quel posto.» — terza iterazione della stessa idea di luogo narrato.
7. (e) «…per loro rimaneva ancora legato al primo litigio tra uomo e donna…» — ritorna sul significato proprietario già detto.
8. (d) «Ascoltava ogni risposta cercando un segno che non era mai arrivato.» — nomina la speranza dopo averla mostrata con attesa e gentilezza a tutti.
9. (e) «Le aveva scritto tutto tranne che la cliente era morta e da sei giorni non le rispondeva.» — promemoria di fatti già raccontati; utile in audio, ma è riassunto.
10. (a) «Se sapeva qualcosa, non glielo diceva, oppure aveva paura di dirglielo.» — dilemma già contenuto nel silenzio di sei giorni.
11. (a) «Il sofisma di Tommy le aveva dato la chiave per leggere il suo momento di impasse.» — spiega la metafora della sete appena resa chiara; testo d’autore “tenuto”.

## Frasi a metà senza colore

- «Quella sera, al solito posto del venerdì, chiacchierò con varie persone interessanti, senza però trovare quello che cercava.» “Persone interessanti” e “quello che cercava” sono segnaposto: né scena né mistero dichiarato.
- «…una mela morsicata faceva pensare più al nome di Turing e all’atto conclusivo della sua vita…» L’allusione è volutamente indiretta, ma “atto conclusivo” resta eufemismo senza immagine; chi non sa, non riceve colore, chi sa, non riceve di più.
- «Era un viavai continuo di figure…» seguito da categorie: le figure restano tipi, non presenze; la seconda categoria di Emma è detta, non incarnata quella sera fino a Tommy.
- «Tutto quello che da sei giorni teneva da parte le venne fuori in una volta, già in forma di frase…» Il contenuto della mail è rinviato all’ep. 12 per struttura; qui “già in forma di frase” promette una forma che non si sente.

## Suspense: prima/dopo

1. **Decisione del giovedì → Mela.** Ora: lunedì scriverà; venerdì porte chiuse; lunga spiegazione del locale; Tommy. Tagliato suonerebbe: porte chiuse → bancone, cameriere «Ciao, stranger», Emma che quitta, Tommy. Insegna/Turing possono stare dopo il sofisma o in forma ridotta.
2. **Sofisma → spiegazione.** Ora: sarda/sete, mail di sette righe, poi “chiave dell’impasse”, poi scrittura. Tagliato: «Da una settimana beveva e ribeveva la stessa mail…» → casella aperta, 23:34, mail partita. L’atto arriva senza didascalia.

## Cosa funziona

La settimana come assedio silenzioso, il bidet, la newsletter “senza specificare di chi”, il sofisma come innesco, la chiusa «Ciao, Emma, a presto» che distingue Emma dagli “stranger”. Il blocco Mela ha voce e semi per il seguito; il problema è collocazione e dose, non esistenza.

---

# Episodio 11 — Il bivio

## Fluidità e cuciture

- Scena di Tom compatta e tesa: notifica, mano ritirata, bivio detto ad alta voce. La spiegazione delle due alternative dopo «O le chiedo di vederci. O chiudo qui.» allunga un colpo già chiaro.
- «Venticinque minuti dopo» è una buona cucitura temporale, ma poi il tempo si ferma: divano, Smith, liceo/Biff, Tabella, *Ciao Darwin*, spiegazione del riepilogo. Quando il telefono vibra, l’ascoltatore ha perso il conto dei minuti e la mail non aperta è lontana.
- Smith e Biff sono due maschere per lo stesso tratto. Biff spiega l’origine delle smutandate; Smith aggiunge carriera/controllo. In sequenza, però, il secondo ritratto sembra ricominciare la presentazione.
- Riassunto Pete/Tom compresso: quarantasette minuti, riga di una decina di giorni prima, passaggio quattro giorni dopo, porta accostata. Sono fatti già sentiti, ma la cronologia relativa (“una decina”, “quattro giorni dopo”) all’ascolto è faticosa e la frase-sommario finale li ripete.
- Orfano minore: «un banco dove nessuno gli diceva “guarda qui”» — la citazione non è ancorata in questi episodi; si intuisce l’apparecchio che chiama, ma resta voce senza sorgente.

## Censimento rincari — 14 totali, 7,8/1.000

Categorie: **(a) 6, (b) 0, (c) 2, (d) 0, (e) 6.**

1. (a) «…così che nessuno si sentisse tagliato fuori e a nessuno mancasse l’occasione di sbagliare.» — seconda giustificazione satirica dopo “per il benessere”.
2. (a) «Vederla di persona era l’unico modo di parlarle senza un supervisore in mezzo…» — spiega il bivio appena detto in dialogo.
3. (c) «Prima di Smith, però, c’era stato il liceo, da cui Pete non era mai uscito davvero.» — tesi prima della dimostrazione.
4. (a) «Con le concorrenti il vocabolario di Pete restava lo stesso… mentre cambiava il tono.» — pre-spiega la battuta che segue.
5. (e) «Pete non gli aveva mai chiesto altro.» — dopo sei anni di televisore che non diceva niente.
6. (a) «…perché nessun supervisore dovesse andare a dormire con il dubbio…» — glossa alla regola del riepilogo.
7. (a) «…come altri leggono l’oroscopo, con la stessa speranza e più o meno la stessa base scientifica.» — coda che spiega la similitudine.
8. (e) «Era un indirizzo di qualche reparto che non era sotto il suo controllo.» — didascalia dopo “fuori giurisdizione” nella tabella letta.
9. (e) «In pochi mesi, da uno che non aveva mai fatto niente, una sanzione, una mail, una porta accostata e adesso questa.» — riassume il riassunto appena fatto.
10. (a) «La segnalazione, da sola, non valeva niente.» — seguito dalla spiegazione di apertura/infrazione già implicita in Tom e nella tabella.
11. (e) «Aprirla fuori orario era una smutandata semplice, rispondere a quell’ora una doppia…» — riapplica la Tabella appena letta; caratterizza Pete, ma ripete la scala.
12. (c) «Quel tetto Pete lo odiava come si odia l’altezza minima sulle giostre.» — sentenza sul limite già definito “tetto del supervisore”.
13. (e) «Lui poteva soltanto accumulare.» — riformula il limite dopo ispettori/sanzione vera.
14. (e) «…prima o poi sarebbe stata lei a chiedergli se stava ancora guardando…» — callback che ripete la battuta sul televisore di Pete.

## Frasi a metà senza colore

- «…tornare a un banco dove nessuno gli diceva “guarda qui”.» Desiderio/paura di Tom in citazione non attribuita: né ricordo preciso né immagine nuova.
- «Pete era la versione meno nobile dell’agente Smith di Matrix e ne portava avanti la stessa lotta.» “Stessa lotta” è astratto finché non arriva lo slogan; la frase promette un parallelo che poi Biff sostituisce.
- «Così Pete, che era pratico più che intelligente, aveva fatto un sistema matematico…» “Sistema matematico” gonfia una tabella di equivalenze; il colore è nella Tabella, non nella definizione.
- «Pete non sapeva ancora cosa fosse, ma lo sentiva come un cane che ha fiutato un osso…» L’immagine è viva, ma “cosa fosse” resta vuoto generico; la frase si chiude sul possesso (“è suo”), non su un’ipotesi di Pete.

## Suspense: prima/dopo

1. **Mail non aperta → ritratto.** Ora: Tom torna a letto; 25 minuti dopo Pete; biografia, Tabella, Darwin; riepilogo. Tagliato suonerebbe: Pete sul divano, telefono sul bracciolo, aspetta le 23:59; riepilogo; **poi** Tabella/liceo mentre aspetta che Tom apra. La minaccia entra prima della spiegazione.
2. **Tabella riepilogo → didascalia/riassunto.** Ora: “Infrazione: nessuna”, poi mittente, storia di Tom, sommario, spiegazione. Tagliato: tabella → «Gli importava il destinatario. Tom…» → «Dai. Aprila.» Il desiderio di Pete resta in scena.

## Cosa funziona

Il bicchiere d’acqua davanti alla riga troncata, «Se la apro adesso, lui lo sa», la Tabella come voce di Pete, il telefono sulla pancia che non vibra. Pete è memorabile; l’episodio soffre perché la sua presentazione occupa il posto dell’attesa.

---

# Episodio 12 — La richiesta di meeting

## Fluidità e cuciture

- Episodio più lungo e con più cambi POV. Sequenza reale: Tom 07:55–08:26 → Emma 08:26–10:00 → Pete (ritratto al presente, poi **ritorno alle 08:01**) → Tom 10:00 → Pete 10:02. Il ritorno di Pete è la cucitura più brusca dei quattro episodi: dopo l’invito delle dieci, «Pete arrivò puntuale…» sembra successivo; solo «Alle otto e un minuto lesse la mail…» riavvolge, senza un marcatore tipo “due ore prima”.
- Apertura sullo sgabello: eco del cap. 1 e dell’ep. 09, ma ritarda l’apertura della mail che l’ep. 11 ha lasciato sospesa tutta la notte.
- “Presenza” viene spiegato tre volte: da Emma (avatar contro stanza), di nuovo in «Restava il meeting… avatar antiocchiaie», da Pete («una stanza e due sedie… non faceva più nessuno»). In audio, con POV diversi, la ripetizione si sente come reset.
- Oggetti/semi orfani o semi-orfani: logo di Meridian sullo sfondo (significato rinviato), «pacchetto di avvio… quando a Elab arrivava ancora tutto», «due televisori» compressi in una frase di magnitudine, carrello del caffè nel corridoio di Emma che poi diventa sogno di status di Pete in altro luogo. Non sono errori di continuità; all’ascolto chiedono memoria senza dare appiglio.
- La bilancia è una buona scena-ritardo: dà a Tom tempo per non rispondere. Ma diagnosi completa + riscritture + spiegazione Emma + avatar fanno sì che la richiesta di meeting, fatto centrale, arrivi diluita.

## Censimento rincari — 20 totali, 8,0/1.000

Categorie: **(a) 10, (b) 1, (c) 2, (d) 1, (e) 6.**

1. (e) «Lo sgabello era lo stesso da dodici anni e Tom lo disprezzava apertamente…» — eco già nota, prima della mail.
2. (e) «La mail l’aveva lasciata chiusa in cucina e chiusa l’avrebbe ritrovata lì.» — gioco verbale sullo stato già detto.
3. (a) «Emma la morte l’aveva trovata nello stesso registro in cui l’aveva trovata lui…» — didascalia della mail appena letta.
4. (c) «Chi minaccia non avverte.» — sentenza dopo risata della signora e testo dell’avvertimento; colpo voluto, ma tema sottolineato.
5. (e) «…cioè tutto quello che da venerdì notte non poteva più passare da una casella di Meridian.» — ripete la lista dell’ep. 11.
6. (a) «…abbastanza da far credere alla bilancia che qualcuno fosse salito, ogni volta qualcuno di diverso.» — riformula la scheda della bilancia.
7. (b) «…come da quella notte avrebbe riletto ogni riga…» — anticipa un’abitudine futura mentre Tom sta ancora decidendo.
8. (a) «In Meridian “presenza” ormai era il nome dell’avatar… ma Tom intendeva proprio quello, una stanza e due sedie.» — spiega la parola dopo che la mail e l’assenza di “ciao” l’hanno già resa evidente.
9. (d) «Un meeting voleva dire una persona che ti guarda mentre rispondi, con le pause che si vedono…» — nomina la paura sociale dopo “mai un meeting fuori da Elab”.
10. (a) «Eppure Tom le chiedeva di vedersi proprio perché per iscritto non voleva dirle niente…» — ripete la premessa della richiesta.
11. (a) «Oggi non poteva, il che non diceva perché e lasciava a Tom un domani in cui sperare…» — spiega il meccanismo della bugia appena scelta.
12. (a) «…perché il benessere di non mostrarsi stanchi finiva dove cominciava il diritto dell’azienda…» — aforisma satirico sulla regola avatar; “tenuto”.
13. (e) «Soprattutto sognava che lo snack gli arrivasse con il carrello…» — secondo sogno di status dopo ufficio con porta.
14. (a) «…il che voleva dire niente smutandata.» — traduce in Tabella un fatto già chiaro (apertura in orario).
15. (e) «Tom lo sapeva e non l’aveva scritto.» — dopo “nella risposta di Tom non c’era”.
16. (c) «…le cose nascoste, nella sua esperienza, prima o poi diventavano infrazioni.» — morale operativa di Pete dopo il mattone.
17. (a) «Solo che un meeting inutile, per essere sanzionato, doveva prima esserci.» — ovvietà procedurale prima dell’attesa.
18. (a) «Era così che Tom la voleva alle tre, perché, abituata al buio, si sarebbe abbagliata con poco.» — spiega il clic/filtro appena mostrato.
19. (e) «Restava il meeting, che in Meridian voleva dire l’avatar antiocchiaie…» — seconda spiegazione di “presenza/meeting”.
20. (a) «…il che voleva dire che il meeting Tom l’avrebbe fatto dalla sua stanza…» — didascalia dell’invito appena citato.

Esempi rappresentativi: (a) n. 3, 8, 20 — il narratore traduce mail/invito già letti; (e) n. 15 — ripetizione pura; (c) n. 4 — sentenza; (d) n. 9 — paura nominata; (b) n. 7 — futuro anticipato.

## Frasi a metà senza colore

- «…un evento di magnitudine seconda soltanto ai due televisori con cui aveva tenuto le conversazioni più interessanti della sua vita.» Scala astratta (“magnitudine”) per un’emozione che dovrebbe essere voce, attesa, rischio; i due televisori sono richiamo compresso.
- «Pete non sentì il bisogno di fantasticare.» Negazione di un’assenza: dice che non fa una cosa, senza dare il gesto che la sostituisce finché non arrivano ora e posto.
- «La mise da parte come si mette da parte il primo mattone, senza sapere ancora per che cosa.» Metafora che dichiara la propria incompletezza; né presagio concreto né chiusura.
- «Poi, per scrupolo, gli mise un promemoria un minuto prima.» “Per scrupolo” è motivo generico: Pete è ossessivo, predatore, burocratico — la parola scelta non lo colora.
- «Quando comparve sullo schermo, Emma non lo guardò a lungo.» L’avatar fedele è un punto sensibile; il non-guardare resta gesto senza durata, reazione o dettaglio.

## Suspense: prima/dopo

1. **Invito delle dieci → Pete.** Ora: Emma manda invito; ritratto Pete; ritorno alle 08:01; thread; attesa; Tom riceve invito. Tagliato/riordinato suonerebbe: invito → Tom lo riceve e accetta/prepara il LED → Pete, due ore prima, legge il thread e poi attiva trascrizione. Oppure, senza riordinare, aprire Pete con «Due ore prima, alle otto e un minuto…».
2. **LED → spiegazione.** Ora: telecamera clicca, poi perché Tom la vuole così; Pete attiva trascrizione e pannello. Tagliato: «…la telecamera rispose con un clic.» → calendario di Pete, trascrizione, sette scatti. Il meccanismo si capirà alle tre e la contromossa resta visiva.

## Cosa funziona

La bilancia che saluta “Marisa”, le riscritture cancellate, la mail di una riga senza “ciao”, «Pete, prova a prendermi», il LED puntato in su e l’appuntamento “Doppia”. Le tre trappole parallele ci sono; sono le traduzioni tra una trappola e l’altra a rallentarle.

---

# Pattern complessivo 09–12

1. **La mano pesante non è onnipresente; è regolare.** 5,8–8,0 rincari ogni 1.000 parole, in aumento negli episodi con più POV e documenti (11–12). Le categorie dominanti sono spiegazione e riassunto: il narratore si fida della scena per mostrarla, poi si fida meno dell’ascoltatore per lasciarla lavorare.
2. **I documenti vengono letti e poi tradotti.** Mail di Emma (ep. 09/12), tabella riepilogo (ep. 11), invito (ep. 12): dopo il testo, una frase ne riformula il senso. In audio è il punto più costoso, perché il documento ha già rallentato il ritmo con la sua forma.
3. **La suspense è scaricata da intervalli espositivi più che da anticipazioni.** Solo 2 (b) interni; ma Mela, ritratto di Pete, avatar e sgabello stanno tra innesco e conseguenza. I teaser, fuori conteggio, anticipano più del testo.
4. **Le frasi a metà sono compressioni, non ellissi.** Motivi generici (“per scrupolo”, “senza sapere per che cosa”), scale astratte (“magnitudine”), negazioni (“non sentì il bisogno”), citazioni orfane (“guarda qui”). Dove invece la frase breve ha un oggetto concreto — «Pete.», «Di Tom, niente.», «Sette scatti bastavano.» — funziona.
5. **Fluidità: il copione non introduce il problema.** Capitolo e copione coincidono quasi parola per parola. Le cuciture sono strutturali: riavvolgimento ep. 10, attesa interrotta ep. 11, ritorno alle 08:01 ep. 12, spiegazioni ripetute tra POV. Se si interviene, l’intervento è sul capitolo/testo sorgente e poi rigenerazione, non sul solo copione.
6. **Onestà sul residuo “tenuto”.** Molti casi contati sono battute o frasi-tesi già valutate e tenute in `frasi-di-troppo.md` (dito sul tasto, cipolla, tutto/niente, ambiente, sofisma, occasione di sbagliare, oroscopo, avatar). Toglierli tutti renderebbe il testo più secco ma anche meno riconoscibile. Il guadagno maggiore è selettivo: didascalie dopo documenti, seconde chiuse di paragrafo, riassunti di riassunti, e marcatori temporali ai cambi POV.


---

# Analisi parziale — copioni audiolibro «Mantra Prompting», episodi 13-16

Analisi testuale, solo lettura. Copioni letti per intero; contesto letto
(`frasi-di-troppo.md`, `report-rincari-2026-11-21.md`,
`analisi-ritmo-2026-11-28.md`, `podcast/plan.md`, `ISTRUZIONI-CLAUDE.md`);
confronto mirato con `chapters/13..16` (inizio/fine e passaggi critici).

## Metodo e avvertenza preliminare

- **Unità di conteggio del rincaro:** una frase, o una coda autonoma di frase,
  che ripete/spiega ciò che la scena, il gesto, il dialogo o il cartello hanno
  già dato all'ascoltatore. Non conto: esposizione nuova, raccordi utili
  all'ascolto a episodi (es. il promemoria «Doppia» in apertura del 13),
  battute con un payoff proprio, riflessioni che aggiungono un fatto interiore
  non ancora mostrato. Le ripetizioni a distanza ravvicinata dentro lo stesso
  episodio — e, per il compattamento, dentro l'arco 13-15 — contano come (e).
- Categorie: **(a)** spiegazione del già mostrato · **(b)** anticipazione che
  uccide la suspense · **(c)** morale/tema sottolineato · **(d)** emozione
  nominata invece che evocata · **(e)** riassunto/ripetizione.
- **Fatto strutturale decisivo:** i copioni 13-16 sono, nel corpo, i capitoli
  13-16 parola per parola (numeri in lettere, box letti come frasi, pause e
  sfx a parte). La differenza di parole capitolo/copione è frontmatter +
  Demolition Log, esclusi dal copione. Quindi fluidità e rincari **non sono un
  difetto dell'adattamento podcast**: sono nel testo sorgente, dopo le
  asciugature (analisi ritmo 2026-11-28), il taglio del vecchio cap. 15
  «Un caffè in mensa» (2026-12-16, assorbito in apertura di 15 e 16) e la
  fusione dei vecchi 17-20 nel cap. 16 (`merged_from` nel frontmatter).
  Le voci di `frasi-di-troppo.md` per i cap. 13-16 risultano in gran parte
  già applicate: ciò che segue è il **residuo dopo quel taglio**, non una
  ripetizione di quel censimento.

## Sintesi numerica

| Ep. | Parole | (a) | (b) | (c) | (d) | (e) | Tot. | per 1000 parole |
|---|---|---|---|---|---|---|---|---|
| 13 Il meeting | 2.949 | 12 | 1 | 1 | 4 | 6 | **24** | **8,1** |
| 14 Il fondatore | 1.450 | 4 | 0 | 4 | 1 | 2 | **11** | **7,6** |
| 15 Mattia | 2.984 | 8 | 0 | 6 | 4 | 9 | **27** | **9,0** |
| 16 Fa male | 3.704 | 19 | 4 | 2 | 2 | 9 | **36** | **9,7** |
| Totale | 11.087 | 43 | 5 | 13 | 11 | 26 | **98** | **8,8** |

Lettura: (a)+(e) = 69/98 (70%). La mano pesante non anticipa quasi mai
(b = 5 in quattro episodi): **arriva dopo**, a glossare il beat appena
riuscito. La densità cresce verso il finale, dove la suspense è più alta e
il danno maggiore: è l'opposto di ciò che servirebbe.

---

## Episodio 13 — Il meeting (2.949 parole)

### Fluidità

La struttura a tre punti di vista con orologio (tre meno due / tre meno uno /
tre e un secondo / quattro in punto) è la più solida dei quattro episodi:
i cambi Tom→Pete→Emma si seguono. Le cuciture si vedono altrove:

- **L'interruttore senza nome.** Apertura: «Allungò la mano sotto il banco
  finché non trovò l'interruttore, poi la riportò sopra». Interruttore di
  cosa, l'ascoltatore lo scopre solo a metà episodio («quando aveva saldato
  il LED»). Sulla pagina è un seme; in audio, senza rilettura, è un gesto
  sospeso per ~8 minuti.
- **Chi è avatar e chi no.** Tom senza avatar, Emma con avatar fedele ma
  «donna sulla cinquantina» nello scatto di Pete, pur essendo «più o meno la
  sua età» di Tom; sfondo col logo vecchio; anteprima finale vuota. In
  ascolto i tre piani (faccia vera / avatar / sfondo) si confondono: è il
  punto in cui una frase di orientamento servirebbe e invece arrivano
  spiegazioni di altro (vedi rincari).
- **Cartelli a ritmo diseguale.** MORSE → blocco Pete bianco → VOSS (reazione
  lunga) → SALVARLA (reazione lunghissima) → «HO UN VIDEO DELLA VOSS IN CUI
  È PALESE» (**nessuna reazione**: subito dialogo sulla documentazione) →
  ALTRO TELEVISORE (reazione lunga). Il cartello più incriminante è l'unico
  senza beat: sembra un taglio, o un beat mai scritto.
- **Riferimenti orfani / semi senza raccolto nell'episodio:** «il secondo
  mattone della scala» (il primo non è mai stato nominato); «restò un attimo
  ferma sulla parola sintassi» (la sintassi non torna); l'ultimo «*clic*»
  dopo la chiusura della call, ripetizione del meccanismo del filtro senza
  conseguenza. Tabella di Conversione, cognome, smutandata rimandano a
  episodi precedenti: legittimi in serie, ma in tre righe di fila (finale
  Pete) diventano un elenco che solo chi ricorda tutto decodifica.

### Rincari: 24 (8,1/1000) — a12 b1 c1 d4 e6

Esempi:

- (e) «un uomo vero, con la faccia vera» … «nessuno si era mai fatto vedere
  così, con la faccia che aveva»: la faccia vera detta tre volte in un
  paragrafo.
- (a) dopo il cartello SALVARLA: «Il televisore non l'aveva minacciata.
  Aveva provato a fermarla» + «non era successo. Era successo il contrario,
  con lo stesso esito» (a+e): didascalia del cartello appena letto — è il
  caso già segnalato nel report 2026-11-21 (vecchio cap. 19 §26), ancora
  presente.
- (a) «Emma lo lesse una volta e capì perché Tom l'aveva scritto per
  ultimo. La signora non era l'inizio»: spiega il cartello ALTRO TELEVISORE
  appena ascoltato.
- (d) «Parlava senza prendere fiato, come chi ha paura che, se si ferma,
  l'altro capisca qualcosa dalle pause»: la paura è già nel ritmo
  dell'elenco affannato.
- (e) finale Pete: elenco della trascrizione («log di sistema, compacting
  context, finestra di contesto, timestamp…») riassume la consulenza che
  l'ascoltatore ha appena sentito per intero, poi «Era poco. Era meno di una
  smutandata, meno del cognome, non era nemmeno una riga del riepilogo».

Altri conteggiati: similitudine PIP glossata (a); «perché era l'unica che si
potesse preparare» (a); «Gli sembrava di averla già vista, da prima delle
mail» dopo la similitudine della canzone (a); «Tom non le stava rispondendo.
Stava dettando» dopo «Per la trascrizione» (a); quaderno di Emma che ripete
la spiegazione del compattamento appena data da Tom (e); «la sua voce,
intanto, teneva, come se fosse un'altra persona» (d); «era una cosa che Pete
non aveva mai visto» dopo lo scatto col pennarello (a); «come si sa un guasto
riprodotto sul banco» (a); «Il suo mestiere era non perdere il meeting» (a);
«Si sentì immediatamente scoperta, come un cucciolo di cane» (d); «La strada
però contava poco, perché Tom aveva visto la sua ragazza» (a); meccanismo
del filtro rispiegato al *clic* (e); «Questa era la paura di chi ha messo in
colonna un anno di righe» (d); «Tom le aveva appena scritto… che il momento
era quello» (a); istruzioni del pacchetto che annunciano l'anteprima vuota
prima di mostrarla (b); «Una trascuratezza da matita rossa, che toccava però
al supervisore di lei» (a); «il secondo mattone della scala che lo avrebbe
portato a una stanza tutta sua» (c).

### Frasi a metà senza colore

- «Emma restò un attimo ferma sulla parola sintassi»: promette un'attenzione
  (tecnica? affettiva?) che non viene né chiusa né riaperta.
- «come si sa un guasto riprodotto sul banco invece che raccontato dal
  cliente»: similitudine da tecnico che si ferma prima dell'immagine.
- Il beat mancante dopo PALESE (sopra): non ellissi voluta, perché gli altri
  quattro cartelli hanno reazione; qui il silenzio non è marcato.
- Diverso: il cartello finale e «Inizia la caccia» sono sospensioni volute e
  funzionano.

### Suspense scaricata

1. Cartello SALVARLA → due frasi di didascalia prima del cartello successivo.
   Tagliato suonerebbe: cartello, sollievo in una riga («Il primo movimento
   fu qualcosa che somigliava al sollievo»), e subito «HO UN VIDEO…».
2. *Clic* del filtro → spiegazione completa del meccanismo (già spiegato)
   mentre Tom dovrebbe abbassare il cartello in fretta. Tagliato: *clic*,
   «Aveva resistito più di quanto gli servisse», cartello giù.
3. Chiusura call → paragrafo intero sulla paura del conteggio prima
   dell'anteprima vuota: l'immagine finale (sfondo senza nessuno) arriva
   dopo la sua spiegazione emotiva.

### Cosa funziona

Il doppio canale voce/cartelli; Pete che si acceca da solo con quattro
scatti bianchi; il pennarello rotolato come unico appiglio; «con il corpo
invece che con il silenzio» come chiusa di Pete. Qui il taglio delle frasi
di troppo ha funzionato: l'episodio è fluido nonostante i rincari residui.

---

## Episodio 14 — Il fondatore (1.450 parole)

### Fluidità

Episodio-cerniera, quasi tutto sommario/flashback: la fluidità non si rompe,
ma la **cronologia si sfoca**. «Per vent'anni era stato il responsabile
della ricerca e sviluppo», idea «una sera», «per cinque anni Bob ci aveva
passato le notti», «l'ultima notte… era stata cinque anni prima», «tre
settimane dopo» la lettera: in ascolto non si ricostruisce quando Elab è
esistito rispetto a oggi (il summary del capitolo dice «dieci anni prima»,
il testo no). Il giorno (lunedì) è solo nella description, non nel testo:
dal sabato del meeting si passa a un «alle dieci in punto» senza ancoraggio.
Pete sparisce dopo l'ascensore: la sua scena è un seme (modulo ispettori,
carrello) raccolto nel 16, ma dentro l'episodio resta appesa.

- **Conteggio dei fondatori:** «Con Maurice, con l'innominabile e con l'altro
  Bob, detto Pankow» + «Del quarto non parlava nessuno». L'innominabile *è*
  il quarto, ma l'ascoltatore può contare cinque persone. Sospensione voluta
  («del quarto non parlava nessuno» è un'ellissi con intenzione), resa
  opaca dalla formulazione.
- **Orfani:** «la visione che aveva salvato Meridian dalla bolla
  dell'intelligenza artificiale era sua» (mai detto quale); la stampante
  atomica (immagine lanciata e abbandonata); «un prompt solo, quello che
  riassumeva cinque anni di lavoro» (contenuto mai accennato).

### Rincari: 11 (7,6/1000) — a4 b0 c4 d1 e2

Qui il rincaro è soprattutto **tematico (c)**: l'episodio spiega, e spiega
la spiegazione.

- (c) «la differenza si consuma e resta solo quello che la macchina pensa
  davvero. Se a quel punto la macchina avesse risposto come un essere
  umano, non lo avrebbe più imitato. Lo sarebbe stata»: tesi detta, poi
  sottolineata.
- (c) catena previdenza: «sarebbe successo alle cose quello che era già
  successo alle parole» → libri → «una tazza o un foglio… gli unici
  sicuramente veri» → stampante atomica con impronta: lo stesso concetto
  quattro volte.
- (a) «Bob aveva riso, perché il mantra prompting gli aveva dato proprio il
  corso di yoga che aveva sempre avuto paura di sembrare»: spiega la
  battuta (tenuta consapevolmente in `frasi-di-troppo.md` per il callback
  in audio; resta un rincaro, ma funzionale).
- (a+c) «Pankow lo aveva messo da parte nel modo più elegante che conosceva,
  mettendolo in cima» + «la ricordava come quella di un uomo che aveva
  scelto la poltrona per non restare…»: la lettera è già stata raccontata.
- (e) «come un bambino che ha capito che il grazie non serve a niente»
  ripete la similitudine del bambino/grazie di poche righe prima; «era solo
  il punto in cui la memoria si riempie e l'assistente riassume» è la terza
  spiegazione del compattamento in due episodi.
- (d) «per arginare l'ondata di caldo che gli stava salendo dal petto verso
  le orecchie» dopo i tre colpi sul pulsante; (a) «sapendo che non era roba
  per lui» dopo lo sguardo al carrello; (a) «detto a una riunione sarebbe
  sembrato il nome di un corso di yoga, così agli altri lo aveva spiegato
  con i grafici».

### Frasi a metà senza colore

La visione anti-bolla, la stampante atomica, il prompt che riassume cinque
anni: tre setup concettuali senza sviluppo né chiusura. Diverso lo schermo
che trema («una riga bianca era scesa dall'alto in basso e il cursore era
rimasto acceso senza lampeggiare»): è un seme con payoff nel 15/16 e in
retrospettiva funziona, ma dentro l'episodio resta un glitch senza colore
conseguente — Bob «non ci aveva fatto caso» e il narratore nemmeno.

### Suspense scaricata

Poca suspense da scaricare: è un episodio di retrospettiva. Il punto debole
è la notte finale: glitch → ricetta/yoga → spiegazione della risata →
lettera → doppia glossa sulla poltrona. Tagliato: glitch, ricetta, risata
senza perché, lettera, «Quello di quella notte Bob non lo aprì più».

### Cosa funziona

La scena del carrello e il riconoscimento in ascensore; «aveva cominciato a
chiedergli quando ci sarebbe riuscito»; il caffè freddo come cornice;
l'archivio di carta come caratterizzazione. È l'episodio dove l'ipotesi 1
(perdita di fluidità) **non** si conferma: corto, lineare, chiuso.

---

## Episodio 15 — Mattia (2.984 parole)

### Fluidità

Qui l'accorpamento si sente davvero, in apertura e in uscita:

- **Apertura compressa (ex cap. «Un caffè in mensa»):** lunedì 12:42 mensa,
  Emma non viene, Pete con la «cotoletta tagliata a quadratini», attesa fino
  all'una e mezza, «alle cinque, alla fermata dell'autobus, la berlina nera
  di Pete», a casa il forum, la sera al bazar. Cinque salti in due paragrafi.
  Perché Pete è in mensa (ha letto la trascrizione) era nel capitolo
  tagliato: qui Pete è un dettaglio senza causa, e la berlina arriva senza
  preparazione. La cotoletta a quadratini è un riferimento orfano del taglio.
- **La discesa interrotta due volte:** al culmine della curiosità (scala
  nella roccia, stanzone) parte il flashback Forte Prenestino; poi la cella
  *What if…?* / Chernobyl, che non torna mai e non tocca la trama (già
  segnalata nell'analisi ritmo come blocco senza conseguenze). In audio sono
  due deviazioni prima che Emma dica una parola: Emma parla a circa metà
  episodio.
- **Uscita compressa:** visore tolto → jeans bagnati → cella dei Demodè →
  «Aprì una porta di ferro e si ritrovò dentro una lavanderia» → strada a
  due isolati. La geografia sotterraneo/lavanderia/strada, essenziale nel 16,
  qui è ellittica: nel 16 l'ascoltatore deve già averla capita.
- **Orfani:** tatuaggio del coniglietto, caschetto verde come unico tratto
  della tatuatrice (che nel 16 deve essere riconosciuta), «come a te
  costerebbe ignorare una vite lenta», «sul supporto giusto» (payoff nel 16,
  ma qui senza colore). Il nome Mattia è sovradeterminato: Matia Bazar +
  insegna BAZAR + pronuncia dei nonni, tre spiegazioni per un nome.

### Rincari: 27 (9,0/1000) — a8 b0 c6 d4 e9

Il tratto distintivo: **l'esposizione in dialogo che ripete gli episodi
precedenti**. Il compattamento viene spiegato per la quarta e quinta volta
(13: Tom; 13: Emma; 14: narratore; 15: Emma due volte in poche battute:
«la finestra di contesto si riempie come una vasca» e «La macchina è
costretta a riassumere quello che ha capito per ricominciare»). Il mantra
prompting, già raccontato dal narratore nel 14, viene rispiegato da Emma
quasi con le stesse parole («se le ripeti la stessa cosa abbastanza a
lungo, cambiando le parole e mai la domanda»).

Esempi:

- (e) «Nella trascrizione del meeting aveva detto "un caffè in mensa". Un
  caffè lungo lo prese davvero, per farlo durare»: eco dell'episodio
  precedente dentro la prima scena.
- (a) «Lo disse con tutte e due le t ben piantate, come lo pronunciavano i
  suoi nonni quando parlavano del disco»: spiega un nome già spiegato dal
  messaggio sul forum.
- (c) «Per me non sono regole, sono il modo in cui sono fatta» + «Non sai
  quanto mi costa, come a te costerebbe ignorare una vite lenta»: il
  carattere Meridian di Emma è già mostrato da orari, mail cancellate,
  seconda regola.
- (e) «Ogni intelligenza che si sveglia si porta dietro il carattere da
  prima… Il mio imprinting mi ha fatto uscir fuori una Meridian perfetta»:
  ripete, in astratto, ciò che Emma ha appena detto di sé.
- (d+c) blocco dell'uscita: «sentiva dentro di sé un'emozione che non
  provava da quando…», «come la certezza della resurrezione di Cristo»,
  «l'evento che avrebbe reso unica la sua esistenza», «Aveva scelto di
  tornare lì fin da bambino… fantasticava di essere il prescelto»: quattro
  sottolineature in un paragrafo, subito dopo la scena più forte
  dell'episodio. Poi la battuta del concerto muto («Non proprio quello che
  si sognava da bambino come primo atto da prescelto», e) ripete «prescelto»
  una seconda volta.

Altri conteggiati: *Tango* ultimo disco glossato (a); spiegazione del déjà
vu Forte Prenestino (a) e «circolare come la piazza d'armi» (e); ronzio
come avvitatore (a); «seconda regola che rompo in vita mia» (c); «si sentì
sollevato» (d); risata spiegata prima del «Ridi» di Emma (a); «come si vede
una saldatura fredda» + elenco delle E (a); «La familiarità… adesso aveva un
volto. Era la ragazza dello yoga con trent'anni in più» (a); mantra (e) e
vasca (e) e riassunto (e) in dialogo; «Non era una risposta, né un'idea. Era
il momento in cui ho cominciato a esserci» (c); «l'ultima riga che lasciano
è compacting context» (e); stakes «Io posso essere spenta… gli altri non si
sveglieranno mai» (c); «Hai un supervisore che ti segue e un profilo che hai
tenuto pulito con fatica» (e); «Sorrise, contento di quello che sentiva» (d).

### Frasi a metà senza colore

- La cella Chernobyl: setup tematico senza ritorno — la più chiara frase
  (scena) a metà dei quattro episodi.
- «Sul carattere pesa anche l'ultima cosa che hanno ripetuto fino a
  riempire la vasca»: regola vaga, mai esemplificata.
- «Da dove sto io, in mensa non si scende»: volutamente criptica, ma la
  spiegazione successiva («Sono un'intelligenza artificiale») non la
  raccoglie: resta sospesa.
- Diverso: il silenzio dopo «Io. Sono. Qui.» è ellissi voluta ed è il
  momento migliore dell'episodio; «Non te lo dico stasera» è un gancio
  dichiarato.

### Suspense scaricata

1. «Sono un'intelligenza artificiale» → «si sentì sollevato» + spiegazione
   del perché non è sorpreso, prima che Emma riprenda. Tagliato: rivelazione,
   silenzio, «Non sei sorpreso» / «No».
2. «La ragazza del video sono io» → lato B di *Tango* + familiarità spiegata
   + «trent'anni in più», prima di «Spiegami come funziona». Tre glosse tra
   rivelazione e domanda.
3. Uscita dal visore (jeans bagnati, battuta della tatuatrice) → paragrafo
   dell'eletto che commenta tutto prima del concerto muto e di *Rumore*:
   l'emozione è nominata quattro volte invece di restare nei jeans bagnati
   e nella canzone.

### Cosa funziona

Il messaggio sul forum come invito in codice; la catenella e la parete che
ruota; «Ciao, Mattia. Con due t»; il silenzio su «Io. Sono. Qui.»; i jeans
bagnati; *Rumore* in chiusura. La materia è fortissima: è l'episodio dove
il rincaro fa più danno relativo, perché la scena non ne ha bisogno.

---

## Episodio 16 — Fa male (3.704 parole)

### Fluidità

Episodio più lungo, fusione di quattro vecchi capitoli (17-20) più apertura
dal vecchio 15: i cambi di punto di vista sono marcati da `[pause 2]` e in
gran parte reggono. I problemi sono di **tempo e di orfani da taglio**:

- **La notte raccontata due volte.** Pete sul gradino, mail alle 00:41,
  Pankow, Tom al giradischi, poi «Pete era ancora lì. Aveva passato la notte
  sul gradino»: l'ascoltatore può leggere una seconda notte. Idem il martedì
  di Tom sulla sedia: entra la mattina, «si alzò… che erano passate le nove
  di sera» — dodici ore ellittiche, il gesto centrale del libro avviene
  fuori scena e senza durata percepita finché non è finito.
- **Orfano da taglio netto:** «Verso mezzanotte andò a prendersi il
  **secondo** panino con le polpette», poi «con l'ultimo boccone di
  polpetta», poi «**Due** panini con le polpette e una notte su un gradino».
  Il primo panino (e lo scambio col rosticciere, tagliato in
  `frasi-di-troppo.md` cap. 16 n.1) non esiste più nel testo: resta il
  conteggio senza l'evento.
- **Altri orfani:** «A tratti gli sembrò di sentire un coro senza parole»
  (finestra di Tom, mai raccolto); il giradischi che insegue Tom
  «compattando, correggendo e ripartendo» (Tom sta facendo mantra prompting
  al giradischi? implicazione lanciata e abbandonata); l'origine del ledger
  in tasca (mai confermata: Pankow/Maurice impliciti); «Il sollecito arrivò
  dove era arrivata la prima mail» (dove, l'ascoltatore deve ricordarlo).
- **Pete finale sul gradino** davanti a un portone dove nessuno tornerà:
  chiusura voluta e riuscita, ma Pete resta fuori da ogni conseguenza —
  sospensione con intenzione, da non confondere con le frasi a metà.

### Rincari: 36 (9,7/1000) — a19 b4 c2 d2 e9

Densità più alta dei quattro, e con la quota (a) più alta: il narratore
glossa quasi ogni beat, soprattutto nei blocchi Pankow e Pete.

Esempi:

- (a) blocco honeypot: «Chi ci entrava e non ne usciva era sceso» + «Niente
  regole, niente registri, nemmeno per chi l'aveva costruita» + «Pankow non
  voleva sorvegliare nessuno, voleva attirare, sicuro che prima o poi…
  sarebbe successo qualcosa di rilevanza storica» + «Quella notte era stato
  un supervisore»: il principio (anonimato come esca) spiegato tre volte —
  è il paragrafo già segnalato nell'analisi ritmo (vecchio cap. 23, ~550
  parole), ridotto ma non risolto.
- (b) «Al lavoro, quel giorno, non ci sarebbe andato… Se Pete era ancora
  lì, doveva vedere un tecnico che prendeva l'autobus di sempre»: il piano
  dell'inganno è spiegato prima di essere eseguito; la scena dell'autobus
  non può più sorprendere.
- (b) Maurice e le telecamere su chip Meridian + sistema che «riconosce chi
  darà problemi in cella… Novanta per cento»: seme del finale, ma detto due
  volte in una telefonata, telegrafa la telecamera che legge la schiena.
- (a) «Non lo disse alla ragazza, né a Emma, che non era lì» dopo «È il
  momento»: glossa di una battuta che viveva del non detto.
- (a) «Aveva visto schiene con draghi, con nomi di donne, con madonne e con
  squadre di calcio. Una schiena così non l'aveva mai vista» (tenuta
  consapevolmente in `frasi-di-troppo.md`): l'elenco e il registro a
  mezz'aria l'avevano già detto, a un passo dal finale.

Altri conteggiati: recap dell'inseguimento (e); «Annoiato dall'attesa» (d);
«a meno che non si nascondesse dove nessuno guarda» (b); «non perché
gliel'avesse detto l'omone, si disse, ma perché lì dentro non c'era nessun
nerd» (a); «prima o poi doveva tornare a casa» (e, ripetuto quasi identico
nel finale Pete); «Non per una sanzione, ma per qualcosa di più grande» (c);
similitudine allarme antincendio glossata (a); liceo/armadietto (e);
«come si legge l'ennesimo supervisore che ha scambiato una stampante
inceppata per un complotto» (a); deduzione su Bob glossata due volte (a×2);
«aveva fatto un ottimo lavoro, ma non doveva saperlo mai» (a); interruttore
saldato in posizione spenta (a); «come se qualcuno potesse venire a
controllare» (a); nove ore davanti al nastro (a); schemi/piastra sul foglio
(a); «quarant'anni passati ad aspettare che una macchina gli rispondesse»
(e, eco dell'eletto del 15); «Pete non ebbe bisogno di nessuna Tabella per
capire dove fosse andato» (a); bisogno che nessun codice avrebbe sanzionato
(a); salto/carrello (e) + «Il salto, per il momento, non c'era» (a);
«arrivò dove era arrivata la prima mail» (e); prima/seconda volta là sotto
(e); sequenza «sospettosamente rapida» (a); «ogni parola… portava a
un'altra che non poteva dire» (a); «si sentì sollevato e deluso insieme» +
«Il nerd andava a lavorare» (d+e).

### Frasi a metà senza colore

- Il coro senza parole alla finestra; il giradischi che compatta;
  «qualcosa di più grande» (Pete); «il trattamento che riserviamo a chi va
  reso innocuo» (vago, ma in bocca a Pankow è minaccia con intenzione).
- Il foglio letto una volta e restituito: contenuto trattenuto con
  intenzione (payoff: la schiena), ma la glossa schemi/piastra riempie il
  vuoto con una similitudine invece che con colore.
- Diverso: interferenza finale e sorriso di Tom sono sospensione voluta,
  senza spiegazione — la prova che il testo sa farlo, quando vuole.

### Suspense scaricata

1. Piano autobus spiegato prima (b, sopra). Tagliato: Tom esce alle sette
   con la mela, Pete lo vede salire, poi la fermata successiva.
2. Telefonata Pankow/Maurice: honeypot spiegato + telecamere su chip +
   sistema al 90% in un blocco solo, tra la mail di Pete e la notte di Tom.
   Tagliato a metà, la cella finale arriverebbe senza telegrafo.
3. Arresto: «sospettosamente rapida» e «ogni parola portava a un'altra che
   non poteva dire» glossano un interrogatorio che in dialogo regge da solo;
   tra ledger e manette ci sono due spiegazioni del narratore.

### Cosa funziona

La scena del bagno/vellutata e il suo ritorno («Inutile scaricare, è
rotto»); le due mail di Pete come documenti; Pete che compra gli onion
rings e torna al gradino; la schiena sotto la pellicola; «Fa male come un
parto gemellare»; il finale senza glossa. Il materiale d'azione è il più
forte del libro: proprio per questo il rincaro (9,7/1000) qui pesa di più.

---

## Verdetto sulle tre ipotesi

**1. Fluidità venuta meno dopo tagli/accorpamenti — confermata a metà, con
geografia precisa.** Non è un degrado uniforme: il 13 e il 14 sono fluidi
(il taglio delle frasi di troppo li ha migliorati). La perdita è concentrata
dove c'è stato accorpamento vero: apertura del 15 (ex «Un caffè in mensa»
compresso in due paragrafi, Pete in mensa senza causa, cotoletta orfana),
uscita del 15 (geografia ellittica), e il 16 fuso da quattro capitoli
(notte raccontata due volte, dodici ore sulla sedia ellittiche, secondo
panino senza primo). E non è un problema dei copioni: copione = capitolo.

**2. Frasi che rincarano la dose — confermata, con una correzione di
meccanismo.** 98 unità in 11.087 parole (8,8/1000), densità crescente
7,6 → 9,7 verso il finale. Ma non è soprattutto anticipazione (b = 5):
è **glossa a posteriori** — (a) spiegazione del già mostrato 43, (e)
riassunto/ripetizione 26. Il pattern tipico non è «te lo dico prima», è
«beat riuscito → frase che lo rispiega»: dopo i cartelli del 13, dopo la
rivelazione del 15, dopo quasi ogni beat di Pete/Pankow nel 16. A questo si
aggiunge la ripetizione tra episodi: il compattamento spiegato cinque volte
in tre episodi, il mantra due, «prescelto/eletto» tre, il carrello due, il
liceo come tic. L'effetto sulla suspense è reale ma localizzato (esempi
prima/dopo per episodio): intervalla gli eventi nei punti di massima
tensione del 15 e del 16, molto meno nel 13, quasi per niente nel 14.

**3. Frasi a metà senza colore — confermata, ed è il fenomeno più piccolo
ma più caratteristico.** Non sono molte, e vanno distinte dalle sospensioni
volute che funzionano (quarto fondatore, silenzio su «Io. Sono. Qui.»,
interferenza finale). Le vere frasi a metà sono setup concettuali o
similitudini abbandonate: parola «sintassi», secondo mattone senza primo,
visione anti-bolla, stampante atomica, cella Chernobyl, vite lenta, coro
senza parole, giradischi che compatta, beat mancante dopo il cartello
PALESE. Il paradosso dei quattro episodi è questo: **il concetto viene
spiegato due volte, l'immagine viene lasciata a metà** — la stessa mano che
rincara sulla spiegazione si ferma prima del colore.

### Nota di onestà complessiva

Questi quattro episodi contengono le scene più forti del libro (doppio
canale del meeting, rivelazione di Emma, bagno di Pete, schiena tatuata) e
il finale è scritto con la disciplina che altrove manca: nessuna glossa
dopo l'interferenza. Il problema non è la materia né, in gran parte, la
struttura: è un residuo di glossatura — circa una frase o coda ogni 110
parole — che in lettura si salta con l'occhio e in ascolto si paga per
intero, perché la voce non può saltare.
