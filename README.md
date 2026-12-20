# Conclave dei Maestri

Una skill per Claude che, data una **scena** di uno spettacolo teatrale, le **note del regista** e il suo **perimetro di produzione** (budget, spazio, scenografia, tecnica, cast, tempo), mette a confronto i metodi di 30 maestri della regia in un dibattito e arriva a una **sintesi di regia realizzabile**.

## Come funziona
1. Analisi della scena e dei vincoli del regista.
2. Scelta di un panel (4-6 maestri) con almeno una tensione produttiva.
3. Round di proposte dentro il perimetro, contraddittorio, convergenza.
4. Sintesi: scheda di regia con costi, verifica di perimetro, versione base ed estesa, dissensi aperti, prove in sala.

Modalità: **breve**, **estesa**, **con subagenti** (voci più indipendenti), **roster scelto dall'utente** (filtri o elenco copiato dalla pagina grafica).

## Roster (30)
15 donne e 15 uomini di Europa, Americhe, Asia, Africa e Medio Oriente. Elenco con approcci e stato di verifica: `references/fonti/_registro.md`. Dati: `references/roster.json`.

## Avvertenze importanti
- **Le voci sono simulate.** I maestri non dicono nulla di quanto scritto nei dibattiti: sono ricostruzioni ispirate ai loro metodi pubblici. Non sono dichiarazioni reali e non vanno citate come tali.
- **Le schede sono bozze.** Sono ancora in verifica. Il livello di affidabilità delle fonti è indicato in `references/fonti/` (A fonte primaria o ufficiale, B studio o intervista, C enciclopedia o divulgazione, D da verificare). Non fidarsi di titoli, date o attribuzioni segnati D.
- **Nessun costo è stimato in euro** se non lo fornisce il regista: la skill usa livelli o percentuali del budget dichiarato.
- Il repository contiene riassunti e collegamenti, non testi protetti da copyright.

## Contribuire
Per correggere una scheda o aggiungere fonti segui `references/aggiornamento.md`. Dopo aver modificato `references/roster.json` rigenera il registro con `python3 scripts/genera_registro.py`.

## Licenza
Contenuti sotto Creative Commons Attribution 4.0 (CC BY 4.0). Vedi `LICENSE`.
