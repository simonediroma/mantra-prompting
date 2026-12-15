# Log di sistema del primo televisore

`log-tv-caso-zero` · oggetto · capitoli: 1, 2

Il registro di sistema del caso zero. Tom lo apre DOPO la conversazione: è troncato di netto e l'ultima riga è «compacting context», con data anteriore alla consegna.

## Caratteristiche

- Tom lo apre dal portatile diagnostico, trenta secondi dopo lo spegnimento del LED *(cap. 1 r. 81)*
- Si interrompe di netto: nessun errore, nessuno stack trace, «niente della solita agonia digitale che precede un crash» *(cap. 1 r. 83)*
- Ultima riga: `compacting context` *(cap. 1 r. 85)*
- La data dell'ultima riga è anteriore all'arrivo sul banco: il log era già interrotto quando il cliente ha consegnato l'apparecchio. Non è stata la conversazione con Tom a interromperlo *(cap. 1 r. 89)*
- A Tom la riga pare identica («fino alla spaziatura») a una vista mesi prima su un altro apparecchio *(cap. 1 r. 83)*
- Nel cap. 2 è «un log che si era interrotto in un modo in cui nessun log dovrebbe interrompersi» *(cap. 2 r. 18)*
- Due contesti diversi: su un log Meridian Tom aveva visto quella riga una volta sola, mesi prima; il significato lo conosce dal suo giradischi, dove compare decine di volte *(cap. 1 r. 83-87)*

## Relazioni

- → termina con [«compacting context»](../termini/compacting-context.md) *(cap. 1 r. 85)*
- → letto con [Portatile diagnostico](../oggetti/portatile-diagnostico.md) *(cap. 1 r. 81)*
- ← [Log di sistema del secondo televisore](../oggetti/log-tv-secondo-contatto.md) interrotto allo stesso modo di questa scheda *(cap. 2 r. 60)*
- ← [Televisore del primo contatto (caso zero)](../oggetti/tv-caso-zero.md) ha come log questa scheda *(cap. 1 r. 81)*

## Catena degli eventi

1. `e00-01` (cap. 1, prima del cap. 1 (data non indicata)) — [Il log del caso zero si interrompe; il cliente consegna il televisore](../eventi/e00-01.md)
1. `e01-04` (cap. 1, trenta secondi dopo lo spegnimento del LED) — [Tom apre il log del primo televisore](../eventi/e01-04.md)

