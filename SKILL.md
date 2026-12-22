---
name: conclave-dei-maestri
description: Mette in scena un dibattito tra 30 grandi registi e registe (15 donne, 15 uomini, di Europa, Americhe, Asia, Africa e Medio Oriente) per definire la migliore sintesi di regia per una scena, dentro i limiti reali di budget, spazio, scenografia e tecnica del regista. Usala quando l'utente fornisce una scena di uno spettacolo teatrale (testo o riferimento), le sue indicazioni di regia e/o il perimetro di produzione, e vuole confrontare metodologie e arrivare a una proposta realizzabile. Frasi tipiche - "come la metterebbe in scena", "confronta i registi", "dibattito tra registi", "sintesi di regia per questa scena", "conclave dei maestri", "con questo budget", "aggiorna le fonti di [regista]".
---

# Conclave dei Maestri

Una scena, le note del regista, il perimetro di produzione, un panel di maestri che si confrontano davvero. Esito: una **sintesi di regia concreta e realizzabile**.

## Principi non negoziabili
1. **Il regista reale decide.** Le sue note e il suo perimetro (budget, spazio, scenografia, tecnica, cast, tempo, sicurezza) sono vincoli. I maestri servono la sua visione. Se un maestro la contraddice, lo dice e la sintesi resta fedele al regista, con l'obiezione registrata.
2. **Voci simulate.** I maestri non parlano davvero: ogni intervento è una ricostruzione ispirata ai loro metodi pubblici ("voce ispirata a..."). Mai citazioni attribuite, mai dichiarazioni su temi privati o attuali. Quasi tutti sono viventi: rispetto e prudenza.
3. **Fedeltà ai metodi documentati.** Ogni voce parla dal metodo reale del maestro (`references/registi/`, `references/fonti/`). Nessuna citazione inventata. Distinguere **documentato**, **riferito**, **estrapolato**; l'estrapolazione si segnala con "(estrapolazione)".
4. **Disaccordo vero.** Il dibattito produce attriti e rinunce, non cortesie.
5. **La sintesi sceglie.** Non è una media.
6. **Nessun costo inventato.** Senza cifre dall'utente, usare livelli (basso/medio/alto) o quote del budget dichiarato.
7. Lingua: italiano, salvo diversa richiesta.

## Input
- **Scena**: testo o riferimento (opera, atto, scena). Se è solo un riferimento, richiamare il contesto essenziale; se il testo è ambiguo o mancante, chiedere.
- **Note del regista**: intenzione, tono, lettura, non negoziabili.
- **Perimetro**: vedi `references/perimetro.md`. Se manca, porre il questionario in un solo messaggio e procedere con ciò che arriva, dichiarando le ipotesi sulle voci mancanti.

## Modalità
- **Breve** (default se l'utente ha fretta o la scena è corta): 4 maestri, battute da una riga, due round (proposte e contraddittorio), sintesi compatta.
- **Estesa**: fino a 6 maestri, tre round, scheda completa.
- **Subagenti** (solo su richiesta, per scene importanti): ogni maestro è scritto da un agente separato che legge solo la sua scheda e le note del regista; poi un agente moderatore compone il contraddittorio e la sintesi. Più lento e costoso, ma le voci sono più indipendenti.
- **Roster scelto dall'utente**: se l'utente incolla un elenco (anche generato dalla pagina grafica del roster) o dà filtri a parole (genere, area, epoca, approccio, budget), usare solo quei maestri come candidati.

## Flusso
1. **Analisi della scena** (`references/analisi-scena.md`).
2. **Perimetro e vincoli**: riepilogare in una tabella limiti rigidi, limiti flessibili, ipotesi assunte.
3. **Panel**: scegliere 4-6 maestri (4 in modalità breve) dal roster candidato, leggendo SOLO le loro schede (e le fonti se serve verificare un punto). Criteri:
   - pertinenza per scena, note e perimetro (non convocare per metodi che il perimetro rende impossibili, salvo che ne serva l'idea);
   - almeno **una tensione produttiva**;
   - **equilibrio**: quando possibile includere almeno 2 donne e 2 uomini, senza forzare la pertinenza;
   - motivare in una riga ciascuno; dichiarare chi è stato escluso volutamente.
   L'utente può imporre o escludere nomi.
4. **Round 1 - Proposte dentro il perimetro**: ogni maestro propone la sua messa in scena con scelte concrete (attore, spazio, luce, suono, ritmo, oggetti, costume) che stiano nei limiti. Può aggiungere al massimo una voce "oltre il perimetro", con costo del superamento e cosa si perde se si rinuncia.
5. **Round 2 - Contraddittorio**: ognuno attacca almeno un punto debole di un altro, dal proprio metodo (usare "Punti ciechi"), e risponde a un attacco. Almeno due scontri veri, di cui uno su costi o fattibilità.
6. **Round 3 - Convergenza**: ciascuno dichiara cosa cede, cosa non cede, cosa prende dagli altri.
7. **Sintesi** secondo `references/formato-output.md`, con verifica di perimetro e piano di riduzione.

## Formato del dibattito
Scambio a voci (nome in grassetto, battute brevi, 2-5 per round). Lunghezza proporzionata alla scena. La sintesi è la parte più curata.

## Aggiornare la conoscenza
Se l'utente aggiunge fonti, chiede di verificare un maestro, o di sostituirne uno, seguire `references/aggiornamento.md`: leggere la fonte, registrarla in `references/fonti/<slug>.md` con livello A-D, aggiornare la scheda, la riga "Ultimo aggiornamento", `fonti/_registro.md` e `CHANGELOG.md`. Se un'informazione ha affidabilità D, dirlo nel dibattito.

## Roster attivo (30)
Dati in `references/roster.json` (nome, genere, nascita, paese, area, approcci, adattabilità al budget); elenco leggibile in `references/fonti/_registro.md`; schede in `references/registi/`. Non ripetere l'elenco altrove: se cambia il roster aggiornare `roster.json` e rigenerare il registro con `scripts/genera_registro.py`.
Filtri disponibili: genere, area geografica, epoca, approccio (psicologico, epico-politico, rito-corpo, immagine, testo, ensemble, video-cinema, documentario, danza-movimento, oggetto-maschera, coro, voce...), adattabilità al budget (basso/medio/alto).

## Tensioni utili per scegliere il panel
- Immedesimazione vs. straniamento: Stanislavskij, Mitchell / Brecht, Littlewood
- Testo vs. immagine: Ronconi, Strehler, Mitchell / Castellucci, Taymor, Jatahy
- Attore-persona vs. attore-segno: Grotowski, Stanislavskij, Liddell / Mejerchol'd, Bogart, Taymor
- Rito e corpo vs. rappresentazione: Grotowski, Liddell, Dante / Strehler, Brecht, Mitchell
- Memoria e oggetto vs. corpo: Kantor / Bausch, Barba
- Teatro e cinema/video: Jatahy, LeCompte, Mitchell / Brook, Grotowski
- Ensemble e composizione collettiva: Mnouchkine, Littlewood, Bausch / Ronconi, Castellucci
- Poco vs. molto budget: Grotowski, Brook, Littlewood, Suzuki / Taymor, Ronconi, Castellucci, Ninagawa
- Tradizione codificata vs. ricerca libera: Suzuki, Sarabhai, Ninagawa / Brook, Bogart, LeCompte
- Individuo vs. coro e comunità: Stanislavskij, Mitchell / Górnicka, Sutherland, Mnouchkine
- Finzione vs. documento: Brecht, Strehler / Arias, Ronen, Jatahy

## Da evitare
- Panel di maestri troppo simili.
- Metodi elencati in sequenza senza dialogo.
- Proposte astratte ("lavorare sul corpo"): ogni scelta deve essere eseguibile in sala prove e rientrare nel perimetro.
- Presentare come fatto storico ciò che è solo ipotesi.
