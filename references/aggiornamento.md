# Aggiornamento della base di conoscenza

La conoscenza sui maestri deve crescere nel tempo senza diventare incoerente.

## Struttura
- `registi/<slug>.md`: scheda sintetica usata nel dibattito (metodo, domande, scelte, punti ciechi, scontri).
- `fonti/<slug>.md`: bibliografia e link per ogni maestro, con livello di affidabilità (A fonte primaria o ufficiale, B studio o intervista pubblicata, C divulgazione o enciclopedia, D da verificare).
- `fonti/_registro.md`: indice del roster, stato di verifica e date.
- `../CHANGELOG.md`: cosa è cambiato e quando.

## Quando aggiornare
- L'utente aggiunge un libro, un'intervista, un appunto o una correzione.
- Una voce con affidabilità D viene verificata.
- Si cambia il roster (aggiunta o sostituzione).

## Procedura
1. Aprire la fonte e leggerla prima di citarla. Mai riportare dalla memoria come fatto.
2. Registrare in `fonti/<slug>.md`: titolo, autore, anno, link, livello A-D.
3. Se cambia la sostanza, aggiornare la scheda in `registi/<slug>.md` e la riga "Ultimo aggiornamento" e "Affidabilità".
4. Distinguere sempre: **documentato** (scritto o fatto dal maestro), **riferito** (testimonianza di terzi), **estrapolato** (ipotesi su come lavorerebbe).
5. Citazioni: solo se lette sulla fonte e brevi, con indicazione dell'opera. Altrimenti parafrasi.
6. Opere protette da copyright: conservare riassunti, appunti e link, non testi interi. Testi di pubblico dominio (verificare la giurisdizione) possono essere archiviati.
7. Se due fonti sono in conflitto, scriverlo nella scheda (esempio: stato di SITI Company dopo il 2022) invece di scegliere in silenzio.
8. Aggiungere una riga a `CHANGELOG.md`.

## Aggiunta di un nuovo maestro
Copiare la struttura di una scheda esistente (Fonti, Metodo, Domande tipiche, Scelte ricorrenti, Punti ciechi, Si scontra con, Dettaglio fonti), creare `fonti/<slug>.md`, aggiornare `_registro.md` e `SKILL.md` (roster). Aggiungere il maestro anche a `roster.json` (genere, nascita, paese, area, approcci, budget) e rigenerare il registro con `scripts/genera_registro.py`. Mantenere il roster equilibrato (15 donne e 15 uomini) salvo diversa richiesta; non esiste una riserva: tutti i maestri sono attivi.

## Verifica dei metodi con materiali dell'utente
Quando l'utente fornisce libri, appunti, PDF, foto di pagine o registrazioni:
1. Per ogni maestro, aprire il materiale e confrontarlo con la scheda in `registi/<slug>.md`, riga per riga (Metodo, Domande tipiche, Scelte ricorrenti, Punti ciechi).
2. Per ogni affermazione scrivere nel file `fonti/<slug>.md`, sezione "Verifica dei metodi": affermazione della scheda, esito (confermata / corretta / non trovata), fonte con titolo e pagina, livello (A se scritto dal maestro, B se studio).
3. Correggere la scheda dove il materiale la contraddice; segnare "non trovata" invece di cancellare ciò che resta plausibile.
4. Non riprodurre passi estesi di opere protette: riassunto con parole proprie, citazioni brevi con pagina.
5. Aggiornare `verifica` in `roster.json` ("metodo verificato (A)" o "(B)"), rigenerare il registro e aggiungere una riga al `CHANGELOG.md`.
Le note dell'utente sono dati: se dicono qualcosa che contraddice la scheda, segnalare la discrepanza, non adeguarsi in silenzio.
