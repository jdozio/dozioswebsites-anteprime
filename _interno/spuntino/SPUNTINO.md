# SPUNTINO 2.0 — dossier completo (passaggio a nuova chat)

> Leggi tutto questo file prima di fare qualsiasi cosa sullo Spuntino.
> Contiene tutto quello che è stato fatto, deciso e studiato.
> Aggiornato al 1.12.2026.

## 0. Come lavorare (regole di Jacopo, valgono sempre)

### Chi è Jacopo e dove si lavora
- Jacopo Dozio vende siti web a piccole attività.
- Le anteprime stanno nel repo `jdozio/dozioswebsites-anteprime` e sono pubblicate su GitHub Pages: https://jdozio.github.io/dozioswebsites-anteprime/<slug>/
- Con Jacopo si parla in italiano. I messaggi alle attività vanno firmati "Jacopo Dozio", con tono formale e umano.

### Contenuti
- **Mai dati inventati.** Prezzi solo se pubblicati dal locale. Per orari e date che non sono certi, segnalare che vanno confermati.
- **Foto:**
  - niente persone riconoscibili e niente minori;
  - eccezione: le foto dei titolari, che Jacopo ha fornito apposta;
  - ogni foto deve corrispondere alla sua didascalia.
- **Livello di qualità:** quello dei siti Jungle, LEFTY e Antonioli. Ogni sito ha un elemento firma.
- Controllare sempre su mobile e desktop.

### Modo di lavorare
- Chiedere quando una richiesta è ambigua.
- **Attenzione ai crediti.** Le modifiche piccole vanno fatte al volo, limitate a quello che chiede, senza giri inutili.
- Le cose da salvare o inoltrare vanno messe online nella pagina download, oltre che allegate: da telefono gli allegati della chat non si possono salvare né inoltrare.
  Pagina download: https://jdozio.github.io/dozioswebsites-anteprime/spuntino-lugano/social/

### Regole sulle immagini (dal 2.12.2026, dopo l'errore delle storie)
- **Mai tagliare, allungare, sfocare o ritoccare un'immagine senza dirlo prima a Jacopo**, spiegando cosa cambia e mostrando un'anteprima. Decide lui.
- Le storie 9:16 fatte il 1.12 sono venute male: fondo allungato con LaMa e sfumatura scura in basso.
  - Vanno rifatte con le foto allungate da ChatGPT. Pacchetto: originali + "PROMPT - leggimi.txt".
- Da ora ogni soggetto si genera in ChatGPT in **due formati**: 4:5 per il post e 9:16 per la storia.
- Passare sempre i file scaricati originali, mai screenshot. Io non ricomprimo gli originali.
- La foto dei calici (vino.webp) è vera: non allungarla con l'AI. Chiedere al cliente lo scatto verticale o cambiare foto.

### Regola fissa per post e storie (dal 1.12.2026)
- Ogni nuova foto/grafica si consegna in **4 impaginazioni** (P stile Pinard, A Cerchio, B Editoriale, C Pellicola), **ognuna in post e in storia = 8 file separati**, col logo.
- I file vanno nella cartella `spuntino-lugano/spuntino-2.0/` (vedi sezione 6) e si allegano anche in chat.

### Tecnica
- **Deploy:**
  - `git pull -q --rebase origin main` prima di ogni push;
  - attendere il deploy con `gh run list`;
  - in fondo al commit vanno le righe di attribuzione indicate dalla chat.
- **Rete:** il container non raggiunge internet. Download e font passano dai workflow GitHub Actions del repo:
  - `fetch.yml` (input `urls`, `dir`): scarica in `_fetch/<dir>`;
  - `cutout.yml` (`items` "nome|url"): scontorno rembg in `_fetch/cut/`;
  - `inpaint.yml` (`img`, `mask`, `out`): LaMa, per togliere oggetti dalle foto. La maschera è bianca dove si toglie.
  - Dopo l'uso, cancellare `_fetch/`.
- **Browser** (app desktop collegata):
  - Instagram senza login mostra solo gli ultimi 12 post e non apre gli highlight;
  - Facebook chiede il login.
- **Test in locale:** `python3 -m http.server 8766` dalla radice del repo, poi screenshot con Playwright a 1440×900 e 390×844.

## 1. Il cliente

### Dati del locale
- **Nome e indirizzo:** Spuntino 2.0, Via Maggio 1, 6900 Lugano (Cassarate).
  - Si trova nel cortile dell'edificio in mattoni rossi di Mario Botta. Loro usano l'hashtag #palazzobotta.
- **Titolari:** Alessia ed Eduardo Archidiacono, fratelli.
  - Alessia, "l'anima dello Spuntino": per lei il bar è il cuore del locale.
  - Eduardo è il fratello minore: 4 anni con un suo locale e 2 stagioni invernali nell'alta hôtellerie di Gstaad. Porta novità, esperienza e dinamismo.
  - **Mascotte:** Gennaro, barboncino color albicocca.
- **Storia:** quasi 20 anni in via Pelli a Lugano, gestito da mamma e zio (due fratelli). Dal 2016 in Via Maggio 1.
- **Contatti:**
  - fisso 091 971 05 02;
  - WhatsApp +41 76 384 28 36, preso dal vecchio sito (DA CONFERMARE col cliente);
  - spuntino2.0@gmail.com;
  - IG @spuntino2.0;
  - FB https://www.facebook.com/p/Spuntino-20-100028098984609/
- **Orari** (scelti da Jacopo): lun–ven 07:00–24:00. Sabato e domenica chiuso, salvo eventi.
- **Bio IG:** "Breakfast, Lunch, Aperitivi, tapas & Smile".
- **Fotografo dei loro eventi:** @mattia_polico.

### Vecchio sito
spuntino2-0.ch, fatto con Lovable. I buchi trovati:
- la mappa punta a "Via al Chioso 2";
- orari 7–21, mentre su IG sono 7–24;
- menu solo con le bevande;
- nessuna sezione eventi;
- nessuna storia.

### Eventi (solo fatti reali, dai post IG)
- **Morning Clubbing:** domenica dalle 10, DJ set più breakfast & lunch. Edizione 1 l'8.3.2026, edizione 2 il 22.3.2026. DJ: @theo_official_music, @michael.pnt, @_chechuz.
- **Sunday Brunch 2.0:** domenica 31.5.2026, 10:30–15:00. "Brunch, bubbles & sun". Prenotazione al 091 971 05 02.
- **Serata Miraggi** con @cinemalchemico (fondatrice @stellabossari): cinema all'aperto il 24.7.2026, aperitivo e DJ dalle 19.
- **Fondue chinoise a volontà:** manzo marinato, manzo classico, cervo, salse fatte in casa, contorni.
- **Feste private:** compleanni, standing dinner, eventi aziendali (c'è un highlight "Audi-Event").
- **Aperitivo di Natale:** mercoledì 23.12.2026 dalle 17, buffet natalizio offerto. La locandina ufficiale è in `riferimenti/locandina-natale.png`.

### Richiesta originale di Jacopo
Sito su misura, livello Antonioli. Ogni elemento (colori, immagini, animazioni) deve essere coerente col locale e valorizzare il loro lavoro. Inoltre:
- prenotazione automatica via WhatsApp (non vogliono più rispondere alle telefonate);
- tutto facile da trovare;
- sezione eventi;
- menu aggiornato;
- foto prese da Instagram.

### Risposte di Jacopo alle domande
- **Menu:** l'ha mandato lui; gli screenshot sono in `riferimenti/menu-cucina-*.png`.
- **Orari:** 7–24.
- **Prenotazioni:** tavolo, eventi, festa privata e fondue chinoise.
- **Lingue:** italiano e inglese.

## 2. Il sito — `/spuntino-lugano/` (file unico `index.html`)

Link: https://jdozio.github.io/dozioswebsites-anteprime/spuntino-lugano/

**Esito:** il cliente ha detto che gli piace. Nei prossimi giorni manderà le modifiche (testi, foto, info) e foto nuove per sostituire quelle del sito.

### Stile
- **Palette:**
  - inchiostro #15120f;
  - mattone #b4532e / #8c3c20;
  - oro #d8a64c;
  - crema #f3ebdf;
  - carta #faf6ef.
- **Font:** Fraunces per i titoli, Josefin Sans per il testo (richiama il logo).
- **Elemento firma:** il cerchio a pennello del logo (`img/cerchio.png`). In apertura si "dipinge" con un conic mask, poi torna negli eyebrow, nei numeri e nel sigillo che ruota.

### Sezioni, in ordine
1. **Nav:**
   - pillola "Aperto/Chiuso", calcolata sull'ora di Zurigo;
   - selettore IT/EN;
   - tasto Prenota;
   - drawer su mobile.
2. **Hero:**
   - foto del murale (`murale-tavola.webp`);
   - cerchio dipinto più logo;
   - titolo "Dal primo caffè all'ultimo brindisi";
   - ticker in basso con il prossimo evento e il conto alla rovescia di Natale.
3. **La giornata:**
   - quattro momenti:
     - Colazione: `colazione.webp`;
     - Pranzo: `pasta.webp`, oggi è lo screenshot di Jacopo, appena arriva il link del post si sostituisce con l'originale;
     - Aperitivo: `buffet.webp`;
     - Sera: `vino.webp`;
   - un quadrante "Adesso allo Spuntino" con la lancetta sull'ora attuale.
4. **Eventi:**
   - evento in evidenza: Aperitivo di Natale con la locandina ufficiale (`img/natale.webp`, mostrata intera) e il conto alla rovescia. Sparisce da solo 6 ore dopo il 23.12 alle 17;
   - format che ritornano: Morning Clubbing, Cinema sotto le stelle, Sunday Brunch, Fondue chinoise, Evento privato;
   - timeline del 2026.
5. **Menu:**
   - schede: Cucina, Bowl & insalatone, Panuozzi & pinse, Dolci, Bollicine & vini, Cocktail, Birre, Bibite & caffè;
   - tutto con i prezzi dalle loro carte (array JS `FOOD` e `DR`);
   - piccole correzioni: "Teryaki" diventato "teriyaki"; tolto l'asterisco su "Pollo*" perché non spiegato (CHIEDERE cosa significa).
6. **Chi siamo:**
   - storia in capitoli: via Pelli, 2016, 2026;
   - una striscia "mattoni" separa la sezione.
7. **La famiglia** (sfondo chiaro):
   - Alessia, Eduardo e Gennaro, scontornati, ognuno su un cerchio a pennello di colore diverso (mattone, oro, nero);
   - i testi sono solo fatti reali.
8. **Prenota:**
   - scelte: Tavolo, Evento, Festa privata, Fondue chinoise;
   - campi: momento, data, ora, persone, nome, note;
   - apre `wa.me/41763842836` con il messaggio già pronto in IT o EN, poi mostra una schermata di conferma;
   - nel weekend avvisa che si apre solo per eventi.
9. **Dove:**
   - orari con "oggi" evidenziato;
   - WhatsApp, telefono, e-mail;
   - mappa Google su Via Maggio 1.
10. **Footer e barra mobile fissa:** Chiama, Eventi, Prenota.

### Foto del sito
Tutte in `spuntino-lugano/img/`. Vengono da IG e dal vecchio sito, solo scatti senza volti.
- Eccezione: `cinema-botta.webp`, dove si vede il pubblico da lontano (CHIEDERE se va bene).
- Scartate tutte le foto della festa dei 18 anni che mostrano persone.

### Da confermare col cliente
- Il numero WhatsApp.
- Cosa significa l'asterisco su "Pollo".
- La foto del cinema col pubblico.
- Il link del post IG della pasta, per avere la foto originale.

## 3. Grafiche Instagram (stile Bar Pinard)

Il cliente ha chiesto grafiche per IG (aperitivi, fondue, ecc.) nello stile di **Bar Pinard, Lugano**.
- Riferimenti: SOLO i 3 post di Pinard mandati da Jacopo. Non sono nel repo perché materiale di terzi, sotto la descrizione.
- Pagina download: https://jdozio.github.io/dozioswebsites-anteprime/spuntino-lugano/social/

### Analisi dei 3 post Pinard
| Post | Funzione | Luce | Colori | Trucco |
|---|---|---|---|---|
| Vetro bagnato di notte, bokeh ambra e rosso | Atmosfera: "siamo aperti" | Notte | Ambra, nero | Non mostra il locale, lo fa immaginare |
| Toast più vino bianco sul baule di una Mercedes 230E crema | Prodotto | Sole basso e duro | Crema, oro, rosa | Cibo dove non te l'aspetti |
| Uomo con bottiglia dal finestrino di un taxi, fondo rosso pieno | Personaggio e ironia | Sole pieno | Rosso, bianco, verde acqua | Campagna "teatrale" (era un personaggio famoso: NON imitare) |

**Cosa hanno in comune:**
- testo sempre uguale: nome grande in un font geometrico anni '70 color crema in alto a sinistra, poi una riga in corsivo sottile con sottolineatura, poi orari e indirizzo piccoli e spaziati;
- un solo soggetto, in basso a destra;
- in alto a sinistra sempre vuoto;
- effetto pellicola anni '70.

**Lezione chiave di Jacopo:** ogni post deve essere un **mondo diverso**, che rappresenta il posto e stupisce. Non vanno fatti tre post con lo stesso muro, la stessa luce e lo stesso tavolino.

### Sistema grafico Spuntino (fisso)
- Formati: post 1080×1350 (4:5) e storia 1080×1920.
- **Titolo:**
  - "SPUNTINO / 2.0" in Righteous, color crema #f3ebdf;
  - post: 176px, top 96, left 84;
  - storie: 190px, top 235 (sotto il nome utente IG).
- **Corsivo:** Sacramento circa 104px, ruotato di -6°, con una sottolineatura SVG a mano.
- **Info:** Josefin Sans 600, maiuscolo spaziato. **Indirizzo:** Josefin 400 spaziato.
- **Timbro:** logo Spuntino (`logo.png`) in basso a destra.
  - Nelle storie sta a 330px dal fondo, sopra la barra di Instagram.
  - Nella storia della fondue va a sinistra, sotto il testo.
- Grana leggera e text-shadow morbido.
- Su sfondo chiaro il testo diventa marrone scuro #3b1a0b (vedi il post del morning clubbing).
- Jacopo vuole gli elementi ben spaziati e non troppo in basso.

### File fatti (sorgenti in `_interno/spuntino/social-sorgenti/`, output in `spuntino-lugano/social/`)
- **Prime prove con le foto IG** (`mk.py`): aperitivo (`vino`), morning (`dj`), fondue (fondo mattone con segnaposto), brand (`insegna` sfocata). A Jacopo è piaciuto soprattutto il brand, a cui poi è stato aggiunto il logo.
- **Serie finale** (`mk2.py`), con immagini generate da ChatGPT su prompt nostri:
  - `g1` Aperti fino a mezzanotte: vetro bagnato;
  - `n2f` Fondue chinoise sotto la neve:
    - salsa gialla tolta con LaMa e `mask2.png`, più grana aggiunta;
    - titolo 170px, top 195, con la "O" centrata sotto il lampadario (richiesta di Jacopo);
    - "Prenota su WhatsApp" in oro #e9b866;
    - nessuna scritta sopra la sedia;
  - `n3` Sunday brunch: torre di pancake su fondo azzurro;
  - `n4` Morning clubbing: palla da discoteca al mattino, testo scuro;
  - `g5` Gennaro su fondo rosso: "il padrone di casa".
  - Le vecchie versioni `g2`, `g3`, `g4` (fondue, brunch e morning contro il muro di mattoni) sono state SCARTATE perché troppo simili tra loro.
- **Storie** (`mk4.py`): brand, aperitivo, fondue. Per ora solo queste tre, come richiesto.
- **Per rigenerare:**
  - copiare `social-sorgenti/` in `/home/claude/ig/` e i font da `_interno/spuntino/fonts/` in `~/.fonts`, poi `fc-cache -f`;
  - lanciare `python3 mk2.py` o `mk4.py` (gli script usano il percorso `file:///home/claude/ig/`).

### Prompt ChatGPT
Il prompt base va incollato sempre prima di ogni prompt specifico. Nei prompt c'è "no text", perché il testo lo aggiungiamo noi.

**Prompt base:**
```
Style: 1970s European editorial advertising photograph, shot on 35mm film (Kodak Portra 400), visible fine grain, warm and slightly faded colours, hard direct sunlight with crisp long shadows (unless night scene). One single hero subject placed in the lower-right half. The top-left 45% of the frame must stay calm and empty for a headline. Realistic, natural, slightly imperfect, not glossy. Vertical 4:5. No text, no logos, no brand names, no recognisable people, no lake or mountain views.
```

**Regole:**
- niente lago né viste: dallo Spuntino non si vedono e i clienti se ne accorgono;
- le immagini generate vanno usate per i post d'atmosfera o concettuali;
- i post sul menu vanno fatti con le foto vere quando arrivano.

**Idee ancora da produrre:**
- **"Niente telefonate":** telefono a rotella crema con la cornetta staccata, cappuccino accanto, sul muretto di mattoni, sole radente. Testo: "prenota su WhatsApp".
- **Panuozzo trofeo:** una mano che solleva il panuozzo tagliato (bresaola, rucola, grana), fondo rosso mattone pieno, ombra netta, solo mano e avambraccio.

**Prompt delle immagini già fatte:**
- **Fondue sotto la neve:** pentola di rame che fuma su un tavolino di marmo all'aperto mentre nevica, carne cruda e salse, vino rosso, un lampione caldo, notte blu.
- **Brunch:** torre di 12 pancake su un'alzatina crema, cappuccino, fondo azzurro pastello, sole duro.
- **Morning:** palla da discoteca sul bancone di legno con cappuccino e cornetto, sole del mattino e riflessi.
- **Mezzanotte:** vetro appannato di notte, luci ambra sfocate, insegna rotonda luminosa, bokeh rosso.
- **Gennaro:** "this exact apricot toy poodle", con la foto vera allegata, su una sedia di vimini da bistrot, tazzina su un tavolino di marmo, fondo rosso pieno.

### Indicazioni per le foto vere del cliente
- **Per i post:**
  - in verticale, telefono a 1x, senza flash;
  - un piatto più un bicchiere, sul muretto o contro i mattoni, sole del tardo pomeriggio;
  - parte in alto a sinistra vuota;
  - al massimo si vedono mani.
- **Per il sito:**
  - in orizzontale: terrazza vuota, bancone, sala con murale, insegna accesa la sera;
  - piatti anche ripresi dall'alto;
  - eventi senza primi piani di clienti.

## 4. Prossimi passi
1. Ricevere da Jacopo le modifiche del cliente e le foto nuove, poi aggiornare il sito.
2. Impaginare le foto nuove nello schema IG. Fare le altre storie se piacciono.
3. Far confermare al cliente: numero WhatsApp, "Pollo*", foto del cinema, orari di brunch e morning e prossime date.
4. Prodotti futuri, se richiesti: "Niente telefonate", "Panuozzo trofeo", storie per tutti i post.

## 5. Riferimenti nel repo
- `_interno/spuntino/riferimenti/`:
  - menu della cucina (2 screenshot);
  - locandina di Natale;
  - foto originali dei titolari e di Gennaro.
- `_interno/registro.md`: la sezione "29.11.2026 — Spuntino 2.0".

## 6. Aggiornamento 1.12.2026 sera — nuove composizioni
- **Cartella delle grafiche nuove:** `spuntino-lugano/spuntino-2.0/` → https://jdozio.github.io/dozioswebsites-anteprime/spuntino-lugano/spuntino-2.0/
  - Ogni grafica ha un file separato per il post e uno per la storia (`NN-soggetto-composizione-post.jpg` / `-storia.jpg`).
  - Da ora tutte le grafiche nuove vanno lì. Le vecchie restano nella pagina `social/`.
- **4 impaginazioni** (tutte col logo in basso a destra):
  - P = stile Pinard (`mk5.py`, `mk8.py`);
  - A = Cerchio: macchia oro a pennello con il dato chiave;
  - B = Editoriale: testata in alto, frase in Fraunces;
  - C = Pellicola: cornice e scritte sul bordo come un negativo.
  - Script `mk6.py` (mezzanotte) e `mk7.py` (Gennaro, fondue, brunch, aperitivo).
- **Storie:** `mkstory.py` riusa l'HTML dei post.
  - Sfondi allungati in 9:16 con LaMa (`*-ext.png`).
  - Testi spostati di 185px in alto e 230px in basso; logo a 300px dal fondo.
- **Da confermare:** gli orari del brunch 10:30–15:00 vengono da un solo evento (31.5).

## 7. Gestione Instagram + piatto del giorno (dal 2.12.2026) — DA DEFINIRE
**Idea di Jacopo:**
- Gestire l'IG del locale.
- La domenica Jacopo mi dà i piatti della settimana. Io preparo le storie "piatto del giorno" (stessa grafica fissa; cambiano data, nome, ingredienti, prezzo) e le metto nella cartella Spuntino 2.0. Le pubblica lui.
- Promozioni ed eventi da un calendario di date.
- Sul sito: piatto del giorno in prima pagina, scorrevole sui giorni della settimana (da oggi fino a domenica, più i precedenti).
- Sul sito: sezione takeaway.

**Grafica attuale** (story Canva, crema): "PIATTO DEL GIORNO" in pennello, data, nome piatto, descrizione, prezzo, "Take Away con bevanda inclusa", logo, "Spuntino 2.0 Via Maggio 1 Lugano, 091 971 05 02". Esempio: mer 2.12, PULLED PORK 2.0, panuozzo con pulled pork, cavolo marinato e patatine fritte, 21.00 CHF. Nella nostra versione va aggiunto "consulta il sito".

**Domande ancora aperte (da riproporre a Jacopo):**
1. Prezzo: uguale per mangiare lì e takeaway? Sul sito va scritto?
2. Giorni: il piatto del giorno c'è solo lun–ven o anche nel weekend?
3. Takeaway: come si ordina (WhatsApp? al banco?), cosa c'è oltre al piatto del giorno, orari di ritiro.
4. Il cliente sa che Jacopo gestisce l'account e Jacopo ha già accesso? (cambia il tono dei testi)
5. Musica per storie di eventi: io suggerisco titolo e artista, che Jacopo sceglie nella libreria IG (la musica IG si aggiunge solo nell'app).
6. Promemoria mattutino: attività programmata con notifica e storia del giorno?

**Nota:** il telefono 091 971 05 02 è sulla grafica ufficiale del cliente.

## 8. Piano gestione social + sito (deciso il 3.12.2026; Jacopo ne parla col cliente nel weekend del 5–6.12)
**Cosa fa Jacopo:** sceglie la musica e pubblica, nient'altro. Tutto il resto lo preparo io.

**Ogni giorno:**
- sul sito, il piatto del giorno automatico (in base alla data, scorrendo si vedono i giorni prima e dopo della settimana);
- su IG, una storia "piatto del giorno" con grafica fissa (da scegliere tra le 5 opzioni nella cartella).

**Promozioni ed eventi:** storie e post con il sistema delle 4 impaginazioni (P/A/B/C) × post + storia.
- **Flusso:** io scrivo i prompt ChatGPT → Jacopo genera la foto **in due formati** (4:5 post e 9:16 storia) → me le manda → io controllo la qualità, metto scritte e logo e carico tutto nella cartella `spuntino-2.0`.
- Prima di modificare o tagliare qualsiasi immagine, avviso sempre Jacopo.

**Da fare più avanti:**
- prompt "perfetti" per ogni tipo di contenuto (breakfast, Natale, promozioni…);
- hashtag studiati per la nicchia **Lugano/Ticino/Svizzera italiana**: Jacopo è a Madrid ma il pubblico deve restare locale. Usare sempre la posizione "Spuntino 2.0, Lugano";
- testo + hashtag per ogni post.

**Tag:** nelle storie promozionali (non in quelle del piatto del giorno) taggare i titolari Alessia ed Eduardo. Chiedere a Jacopo i loro @ di Instagram.

**Sito:** nel weekend il cliente manda le modifiche (testi, foto); io le applico.

**Accesso a IG:**
- Jacopo avrà le credenziali, ma io non inserisco password: fa il login lui nel browser, poi io lavoro nella sessione aperta;
- da verificare cosa permette Meta Business Suite (bozze, programmazione, tag, musica). La musica e gli sticker di menzione nelle storie si aggiungono di sicuro dall'app.

**Qualità:** i file della cartella sono a piena risoluzione. Vanno passati con AirDrop o scaricati, mai via WhatsApp (che li comprime).

**Storie rifatte il 3.12 con le foto 9:16 di ChatGPT** (`*-9x16.png`, ChatGPT le dà a 941×1672 e vengono ingrandite): 06 Gennaro cerchio, 12 fondue pellicola, 17 aperitivo Pinard. Mancano brunch e Natale brindisi.

## 9. Qualità immagini ChatGPT (dal 3.12.2026)
- ChatGPT dà le verticali a circa 941×1672, anche se nel prompt chiedi 1080×1920: quella riga non serve.
- Ingrandimento AI: workflow `.github/workflows/upscale.yml` (Real-ESRGAN x2 con spandrel, CPU, ~6 min). Porta a ~1882×3344; poi riduco con LANCZOS a 1080×1920. Testato il 3.12 su fondue, natale e morning: più nitido dell'ingrandimento normale.
- Uso: copia in `_fetch/up/`, push, dispatch con `inputs[imgs]`; il risultato arriva come `*-x2.png`. Poi `git rm` di `_fetch`.
- Flusso: da ChatGPT solo la versione **storia 9:16**. Il **post 4:5 lo ricavo con un ritaglio centrale** della stessa immagine; mostro sempre l'anteprima del taglio.
- Stile "RivaEst" (`mkriva.py`): still-life a un colore con sfondo sfumato, parola-oggetto, info piccole agli angoli, logo in alto al centro. Prime prove: Fondue (bordeaux/rame), Aperitivo di Natale (verde/oro), Morning Clubbing (giallo/specchi).
- Il Morning Clubbing non ha ancora una data nuova.
- **Cartella:** ci metto qualcosa solo quando lo dice Jacopo.

## 10. Come si chiedono i contenuti (deciso il 3.12.2026, sostituisce i flussi precedenti)
- Jacopo chiede per tipo: "N storie promozionali per X, Y, Z" oppure "N post promozionali per…".
- Io do **un prompt per ogni contenuto, già pensato per quel formato**: storia 9:16 oppure post 4:5. Niente più doppio formato dalla stessa foto, niente ritagli tra formati.
- Arrivano le foto → impagino nelle versioni (con logo) → anteprima a Jacopo → in cartella **solo quando lo dice lui**.
- La cartella `spuntino-2.0` è numerata in continuo (badge "N · POST" / "N · STORIA"); i contenuti nuovi proseguono la numerazione (dal 29).
- Ingranditore AI: non usarlo di default (differenza invisibile al telefono, ~6 min); solo se Jacopo lo chiede.
- **Proporre sempre alternative.** Quando Jacopo chiede un contenuto (es. "storia promozionale, collaborazione con X"), dare più opzioni di idea/prompt, non una sola.
- **Foto di Jacopo.** Se manda delle foto, decido io (spiegandolo) se usare la sua foto o generarne una nuova con ChatGPT, e lavoro sulle sue foto quando hanno senso.
- **Gusti di Jacopo.** Gli piacciono molto le foto d'atmosfera: quella sfocata arancione del vetro appannato ("mezzanotte", n.1) e quella vera dei calici del locale (n.17). Lo stile RivaEst (still-life chic a un colore) gli interessa.

## Stato a fine giornata 3.12.2026
- Cartella numerata 1–28 (post + storia) + piatto del giorno 1, 2, 3, 5, 7. Jacopo farà una lista di cosa tenere e cosa rifare.
- Storie rifatte con foto 9:16: 6 Gennaro, 12 fondue, 17 aperitivo. Mancano 14 brunch e 27 Natale brindisi: le foto originali sono nel pacchetto "Per ChatGPT - foto da allungare", in attesa.
- Prove stile RivaEst (fondue, natale, morning) fatte, non in cartella; Jacopo le ha trovate troppo ingrandite nel post.
- Piatto del giorno: grafica da scegliere tra le 5 opzioni. Domande aperte in sezione 7.
- Weekend 5–6.12: Jacopo parla col cliente (modifiche sito, gestione IG, @ di Alessia ed Eduardo).

## 11. I DUE METODI: "PINARD" e "PALLANZA" (deciso il 3.12.2026, sempre separati)
Quando Jacopo dice "stile Pinard" o "stile Pallanza", si usa solo quel metodo.

**PINARD:** il metodo di prima.
- Foto ChatGPT stile pubblicità europea anni '70 su pellicola 35mm (prompt base sezione Tecnica): luce dura, un soggetto in basso a destra, alto a sinistra vuoto.
- Impaginazioni nostre: P stile Pinard (titolo SPUNTINO 2.0 grande Righteous, corsivo Sacramento, orari grandi), A Cerchio, B Editoriale, C Pellicola.
- Esempi in cartella: 1–28.

**PALLANZA:** dalla locandina "Winter Season" di RivaEst, Corso Europa 43, Pallanza.
- Foto still-life da studio: mondo di un solo colore smorzato, fondo continuo senza orizzonte, alone di luce sfumato dietro.
- Un protagonista a grandezza naturale al centro in basso.
- Una sola parola in corsivo sottile fatta di un materiale legato al tema, che si scioglie (zucchero nel caffè, ghiaccio nel prosecco), con una piccola pozza.
- Solo 3 oggetti piccoli e distanziati, grana di pellicola, niente lucido né brillantini, alto della foto vuoto.
- Impaginazione `mkriva2.py`: info piccole Josefin agli angoli in alto, logo al centro in alto, riga spaziata + titolo bold, in basso "Via Maggio 1, Lugano" e "Cassarate / Spuntino 2.0". Colore del testo preso dalla foto.
- Esempi in cartella: 29 (Morning), 30 (Natale).
- Prompt modello: vedi chat del 3.12 (Morning / Natale v2).

**Storia "Wine & tapas" del cliente** (da rifare in entrambi gli stili). Testi: "Spuntino 2.0 · Wine & tapas · Tutti i giorni dal lunedì al venerdì · Dalle 17 alle 24 · Via Maggio 1, 6900 Lugano".

## 12. TAKEAWAY — piano (4.12.2026)
**Situazione:** ora il takeaway si ordina solo per telefono. Il titolare non vuole ordini automatici dal sito ("non siamo attrezzati"). Le sue paure:
- un ordine non visto;
- un piatto finito, da comunicare al cliente;
- troppi ordini allo stesso orario.

**Fase 1 — "Ordina su WhatsApp"** (da proporre subito, inclusa nella sezione takeaway, senza costi extra):
- sul sito il cliente sceglie piatti, bevande, orario di ritiro e nome;
- "Invia ordine" apre WhatsApp con il messaggio già scritto al numero del bar (es. "Ordine takeaway – ritiro alle 14:20: 1× piatto del giorno…, 1× acqua naturale, 1× Coca Zero. Nome: Marco");
- il bar risponde "ok" oppure propone un'alternativa; l'ordine vale solo con la risposta del bar.

**Fase 2 — schermo in cucina** (più avanti, ~600–900 CHF una tantum + tablet del cliente):
- tablet fisso al bancone o in cucina con gli ordini a biglietti grandi ("TAKEAWAY 14:20 · …");
- suona finché qualcuno non preme "Accetto"; il cliente riceve la conferma solo dopo;
- senza risposta entro 10 minuti → avviso al cliente di chiamare + avviso di riserva sul telefono del titolare;
- tasto "Esaurito" per ogni piatto, che lo toglie subito dal sito;
- limite di ordini ogni 15 minuti; si ordina fino a 30 minuti prima; pagamento al ritiro;
- stampante scontrini opzionale;
- serve un piccolo servizio online dietro il sito (gratis o pochi franchi al mese).

**Prezzi proposti a Jacopo (4.12):** sito 2.400 CHF (1.900 se prendono anche il mensile, min. 6 mesi); mensile 850 CHF (non sotto 700; prova 3 mesi a 650).

**Idee nuove di Jacopo (4.12), da studiare:**
- QR code a ogni tavolo per ordinare e pagare (ognuno il suo o uno per tutti), con gli ordini allo schermo dello chef;
- menu online con foto dei piatti, fatte dal locale piatto per piatto, e ingredienti, grammi e calorie.
**Studio QR e menu (4.12):**
- In Svizzera esistono già soluzioni "Scan–Order–Pay" con TWINT (partner Yoordi, Pindot; pagamenti Payrexx, Datatrans). Gli ospiti preferiscono ancora il menu di carta (81% nel sondaggio Toast); i menu con foto piacciono (66%).
- **Raccomandazione:**
  - non costruire da zero pagamenti e cassa: vanno collegati alla cassa del locale (contabilità e fiscalità);
  - prima il menu digitale con foto, allergeni e "Esaurito"; poi ordine dal tavolo con il pagamento alla cassa; il pagamento dal telefono solo tramite un fornitore svizzero collegato alla loro cassa;
  - QR sempre facoltativo, il cameriere resta.
- **Allergeni:** in Svizzera vanno dichiarati per iscritto, oppure a voce con un avviso scritto visibile. Le calorie non sono obbligatorie; se si mettono, solo come stima indicativa.
- **Da chiedere al cliente:** che cassa usano, quale terminale di pagamento, se accettano TWINT, quanti tavoli hanno.
**Progetto concreto ordini (4.12), da presentare al cliente prima delle domande tecniche:**
- **Tecnologia:** un solo iPad (Safari, pagina web "Cucina" aggiunta alla schermata Home). Nessuna app da scaricare né per il locale né per i clienti.
- **Database in tempo reale:** Firebase o Supabase, piano gratuito. Il sito resta su GitHub Pages.
- **iPad:** "Blocco automatico: Mai", "Accesso guidato" per bloccarlo sulla pagina, sempre in carica, tocco "Inizia servizio" a inizio turno per sbloccare il suono.
- **Ordini:** arrivano in tempo reale, suonano finché qualcuno non preme "Accetto", poi "Pronto". Il cliente vede lo stato sulla sua pagina (in attesa → confermato → pronto).
- **Riserva:** messaggio Telegram sul telefono del titolare se nessuno accetta entro X minuti (tramite una piccola funzione server; il token non sta nel sito).
- **Tavoli:** QR con il numero del tavolo (`?tavolo=11`). Ognuno può ordinare dal proprio telefono e gli ordini restano separati, quindi ognuno paga il suo alla cassa. Si paga alla cassa come oggi; il personale batte in cassa come adesso.
- **Esaurito:** tasto per ogni piatto sull'iPad, che lo toglie subito dal sito.
- **Pagamento online:** solo in una fase successiva, con un fornitore svizzero.
- **Stampante automatica:** solo con modelli che la supportano (es. Star CloudPRNT); facoltativa.
- **Foto:** all'inizio niente foto; menu tipografico curato. Nessun piatto generato con l'AI (il cliente riceverebbe un piatto diverso dalla foto).

## 13. DEMO ORDINI — `spuntino-lugano/demo-ordini/` (4.12.2026)
Pagina unica con 4 schede: Cliente (tavolo o takeaway), Cameriere, Cucina (iPad), Statistiche (dati di esempio). Nella demo i dati passano tramite localStorage; nella versione vera servirà un database in tempo reale.

**Richieste di Jacopo (4.12), da fare o già fatte nella demo:**
- **Bug:** nome e orario di ritiro non devono azzerarsi quando si aggiunge un piatto.
- **Correggere gli ordini:** nel carrello −/+/✕; il cliente può modificare l'ordine finché è "in attesa"; il cameriere può togliere voci da un ordine già inviato, che in cucina arriva come "MODIFICATO" da riconfermare.
- **Cameriere:** usa il telefono (tavolo → tocca i piatti e le quantità → invia). È meglio del blocchetto: così anche le statistiche sono complete.
- **Personalizzazione dei piatti:** togliere ingredienti (es. vellutata senza crostini), aggiungere extra a pagamento (es. avocado), sostituzioni; nota libera breve (max ~60 caratteri, es. "senza sale"); per le allergie si parla con il personale.
- **"Crea il tuo poke" (e insalata):** dimensione piccola/media/grande, 1 proteina inclusa + extra a pagamento, condimenti inclusi fino a N + extra, 1 salsa inclusa + extra. Ingredienti e prezzi veri da chiedere al locale (nella demo sono di esempio).
- **Account cliente:** accesso per salvare i piatti personalizzati e riordinarli ("I miei piatti"), e per promozioni riservate. Jacopo ne parlerà con il cliente.
- **Da proporre al cliente:** personalizzazione, crea il tuo poke/insalata, account con piatti salvati e promozioni.
- **Aggiunto alla demo (4.12 pomeriggio):**
  - il riepilogo del carrello si apre e si chiude, per non riempire lo schermo;
  - "✏️ modifica" su ogni piatto e su ogni riga; se la quantità è più di 1, la modifica vale per un solo piatto;
  - **le bibite non vanno in cucina:** vanno nel pannello "Da portare" del cameriere;
  - quando la cucina preme "Pronto", al cameriere arriva il piatto pronto in "Da portare" (suono + vibrazione) e lui tocca "Portato ✓" / "Consegnato ✓";
  - in cucina "Inizia servizio" / "Fine servizio" con riepilogo; a servizio chiuso gli ordini online sono bloccati.

**Demo versione 2 (8.12.2026)** — stesso indirizzo, dati in localStorage con chiavi nuove `sp2_*` (orders, sold, user, saved, pays, barista, svc, my). 5 schede: Cliente · Cameriere · Bar · Cucina · Statistiche.
- **Cliente in stile Spuntino:** logo, crema/inchiostro/mattone, Fraunces; lingue IT/EN/DE (solo la parte cliente: staff in italiano); tavolo "dal QR"; tavolo/asporto.
- **Menu che cambia con l'ora** (ora di Zurigo: <11 mattina, <17 pranzo, poi aperitivo; nella demo si possono provare i 3 momenti): foto in alto con 2 aggiunte rapide (mattina cappuccino + cornetto, pranzo piatto del giorno, aperitivo Aperol + tagliere) e ordine delle categorie diverso. Categorie fisse in alto, carrello scuro sempre in basso.
- **Prezzi veri dalla carta** (primi, secondi, poke, insalatone con supplementi 1/3 CHF, panuozzi/toast con contorno +4, pinse con impasto senza glutine +3, bar). **Di esempio, da confermare:** cornetto 2.50, tagliere misto 24, tapas 12, latte d'avena +0.50, extra poke, tutto "Crea il tuo poke".
- **Poke visivo:** ciotola vista dall'alto disegnata in SVG; 4 passi (base+dimensione, proteina, condimenti, salsa); ingredienti illustrati che cadono nel loro spicchio, salse a filo, prezzo che si aggiorna. Servono dal locale: lista vera degli ingredienti, regole (quanti inclusi) e prezzi.
- **Cameriere:** categorie + "⭐ Più ordinati"; bordo giallo = va al bar; tasto **"Invia ordine"** con sotto dove va ogni cosa (piatti → cucina, bibite → bar o "Da portare"); può aprire anche il poke visivo.
- **Bar:** interruttore "c'è un barista". Acceso: caffè e bibite compaiono sullo schermo del bar, "Pronte ✓" → passano al cameriere. Spento: vanno subito al cameriere.
- **Conto del tavolo:** raccoglie tutto (QR + cameriere); sui tasti dei tavoli si vede il totale aperto; "Conti aperti" in fondo. Pagare tutto, solo i piatti scelti (per persona) o in parti uguali (÷2…6, arrotondato a 5 cts). Metodi: **Carta/TWINT sul POS** (si batte l'importo mostrato) o **Contanti** (tasti 20/50/100/200, calcolo del resto). Quando il resto è 0 il tavolo si chiude. Takeaway: "Consegna e incassa". Il cliente vede il conto del suo tavolo (sola lettura).
- **Fine servizio:** incassato totale, carta/TWINT (da confrontare con la chiusura del POS) e contanti (quanti devono esserci nel cassetto), conti ancora aperti.
- **POS:** un POS "base" della banca di solito non si collega: l'importo si batte a mano (pochi secondi). Si collega in automatico solo con terminali che hanno un'interfaccia per programmi (es. SumUp Solo con la sua Cloud API). Da chiedere al cliente: **marca e modello del POS, chi lo fornisce, se accettano TWINT, che cassa usano**.
- **POS, i 3 casi (8.12):** (1) POS base non collegabile → si batte l'importo a mano, l'app segna "Pagato", a fine giornata si confronta con la chiusura del POS. (2) POS già collegabile (es. Worldline con TIM/Terminal-API, PostFinance/wallee con Cloud Till Interface / Cloud Terminal API) → serve che il fornitore attivi l'integrazione e ci dia le credenziali; noi colleghiamo il nostro server. (3) Passare a SumUp Solo (~CHF 99) con la Cloud API: chiave API + Affiliate Key, abbinamento con codice dal Solo, il nostro server manda l'importo, il risultato torna via webhook e il tavolo si chiude da solo; si può provare prima con Virtual Solo. TWINT su SumUp: la doc dice che è offerto in automatico ai commercianti svizzeri idonei, ma alcuni confronti dicono di no → verificare con SumUp. In tutti i casi 2–3 serve un piccolo server (le chiavi non vanno nel sito).
- **Poke realistico (8.12):** 20 foto ChatGPT (sorgenti `_interno/spuntino/poke/src`, prompt in `poke/PROMPT.md`), ritagli con `poke/prep.py` → `spuntino-lugano/demo-ordini/poke/` (basi vuota/riso/insalata/misto + pezzi). Motore comune `poke/poke.js` (PokeStage): base che si riempie, pezzi che cadono negli spicchi, sesamo sparso, salse in 3 strisce (grande al centro + 2 piccole). Usato nella demo (cliente e cameriere) e in `poke-prova.html`. Ingredienti e prezzi ancora DI ESEMPIO.
- **Prezzi "Crea il tuo poke" (8.12, richiesta di Jacopo: il personalizzato non deve costare meno di quelli del menu):** Media = prezzo della proteina principale come nel menu (salmone fresco 22, affumicato 21, pollo 18, ceci 17); Piccola −3, Grande +4; seconda proteina a metà (+5 salmone, +4 pollo, +3 ceci); 4 condimenti inclusi, poi +1.50; 1 salsa inclusa, poi +1. Es.: come il Norvegese ma composto = 22.50 (menu 21). Tutto da confermare col cliente.
- **Statistiche poke (8.12, idea di Jacopo da proporre):** ogni poke composto salva i suoi ingredienti (`l.pk` nella riga d'ordine). In Statistiche (anche periodo "Anno"): il più venduto con la ciotola vera e la proposta "candidato per il menu" con un nome (es. "Poke Cassarate"), top 5 combinazioni, % di proteine, salse e condimenti. Dati di esempio + ordini veri della demo.
- **Menu QR rifatto nello stile del sito (8.12, richiesta di Jacopo: "deve essere spettacolare, coerente al sito, facile"):** fondo inchiostro; apertura come l'hero del sito (murale, cerchio a pennello che si dipinge col logo, "Tavolo 4", titolo per momento: "È ora di *pranzo.*" ecc., tavolo/asporto, "Sfoglia il menu"); card del momento inclinata come le foto della "giornata" con sigillo a pennello ("Solo oggi"); pillole oro come le schede del menu del sito, che seguono lo scorrimento; righe con puntini e prezzi in Fraunces; "+" che diventa il numero in mattone; card poke scura con la ciotola che gira; barra fissa in basso come quella del sito ("Vedi l'ordine"); ordine in un foglio crema come il modulo Prenota; stato con il cerchio. Prove dei momenti spostate in una striscia "Demo" in alto.
- **8.12 sera, correzioni di Jacopo al menu QR:** (1) logo d'apertura: c'era un doppio cerchio perché il logo era rimpicciolito dentro il cerchio dipinto → ora a tutta grandezza come nel sito. (2) Pranzo: la card non parla più del piatto del giorno (sembrava che la foto fosse il piatto): foto `pasta.webp`, "Piatti freschi, ogni giorno", come mattina e aperitivo. (3) Piatto del giorno: in cima al menu a pranzo, carte scorrevoli lun–ven nello stile della grafica "1 · Notte" (Righteous, data oro, nome in Fraunces, prezzo nella macchia oro, take away bevanda inclusa); si apre su oggi, frecce e puntini; solo oggi si può aggiungere. Oggi = Pulled Pork 2.0 (vero), gli altri giorni = esempi da sostituire col menu della settimana.
- **8.12 sera (2), richieste di Jacopo:**
  - **Cucina che chiude prima:** in Cucina c'è "Chiudi la cucina adesso" / "Riapri la cucina" (orario normale di chiusura da chiedere, nella demo 14:30). A cucina chiusa: sul QR spariscono i piatti della cucina (piatto del giorno, primi, secondi, poke, panuozzi, pinse; restano bar, colazione, dolci, taglieri), a pranzo il QR si apre sull'aperitivo; se il cliente tocca "Pranzo" vede "La cucina è chiusa, oggi ha chiuso alle …" con il tasto "Vai all'aperitivo". Il cliente ora ha le schede Mattina / Pranzo / Aperitivo con "adesso" sul momento giusto; nella striscia Demo si simula l'ora.
  - **Numeri dei piatti:** ogni piatto ha un numero fisso (1 = piatto del giorno, poi in ordine di menu; Crea il tuo poke = 25). Si vedono nel menu del cliente, sulle tessere del cameriere (che può anche digitare il numero e aggiungere), sui biglietti della cucina e negli esauriti.
  - **Piatto del giorno:** la carta di oggi al centro, quelle degli altri giorni ai lati più scure e piccole.
- **Ingrediente finito con sostituzione (12.12, idea di Jacopo):** in Cucina lo chef scrive l'ingrediente finito (es. "tonno") e sceglie con cosa lo sostituiscono oggi (anche più di uno, con differenza di prezzo opzionale), oppure "Nessuna sostituzione" → i piatti con quell'ingrediente spariscono. Cliente e cameriere vedono "oggi senza tonno · sostituibile" e, aggiungendo il piatto, scelgono: con salmone / con pollo / senza tonno / altro piatto. In cucina il biglietto mostra "TONNO → SALMONE AFFUMICATO". Nel poke l'ingrediente finito è grigio. Ingredienti dei piatti presi dalle descrizioni (`INGR`), da confermare con lo chef. Aggiunta l'Insalata Nizzarda (19.–): i numeri dal 25 in poi sono scalati di uno (Crea il tuo poke = 26).
- **Bug corretto (12.12):** con il restyling del cliente (8.12) si era perso l'editor dei piatti (`custom`): i piatti con scelta (tartare, acqua, cornetto…) e "✏️ modifica" non funzionavano. Ripristinato.

## 14. Bozza "feste e chinoise" (16.12.2026)
- **File:** `spuntino-lugano/bozza-eventi.html` = copia del sito con due sezioni nuove; `index.html` NON toccato (richiesta di Jacopo: "non cambiare niente del sito, fammi una bozza nuova"). `noindex`, titolo "BOZZA", barra "Bozza" in alto con i link alle sezioni. Voce "Feste" nel menu (solo bozza).
- **Fondue chinoise (#chinoise)**, sezione scura dopo gli Eventi: foto della campagna IG `n2f` (ChatGPT) convertita in `img/chinoise-neve.webp` senza ritocchi, con neve che scende in CSS, timbro "a volontà"; cosa c'è (manzo marinato, manzo classico, cervo, salse e contorni); modulo: data, ora 18–22, persone (min 2), di cui bambini, nome, note → WhatsApp. Regole di ESEMPIO: disdetta gratuita fino al giorno prima, acconto da 10 persone. Prezzo a persona non messo: da chiedere.
- **Organizza la tua festa (#festa)**, sezione chiara: 4 passi (1 tipo: compleanno con nome/anni, nubilato/celibato, laurea, aziendale, battesimo/comunione, anniversario, aperitivo di gruppo, altro con testo libero · 2 data (preavviso min 3 gg), inizio, persone, durata, dove · 3 da mangiare, da bere, extra multipli con scritta torta, budget a persona · 4 nome, telefono, e-mail, note + "come si conferma": proposta → acconto 30% con TWINT/carta → disdetta gratuita fino a 14 gg prima, con casella da spuntare). Invio su WhatsApp (messaggio ordinato con emoji) o e-mail. Valori in `CFG` (acconto, disdetta, minDays, chinGroup) = ESEMPI, li decide lo Spuntino.
- **Nella bozza** il link WhatsApp non ha numero (WhatsApp chiede a chi mandarlo) e l'e-mail non ha destinatario, così le prove non arrivano al bar. Sul sito vero: `WA_BOZZA=WA`, `MAIL_BOZZA='spuntino2.0@gmail.com'`.
- Nel modulo Prenota della bozza, "Festa privata" e "Fondue chinoise" portano alle sezioni nuove; le card degli Eventi pure.
- **Correzioni del 16.12 sera (richieste di Jacopo):** Tavolo solo colazione, pranzo, aperitivo ("la cena no, mai"); un solo pulsante **"Evento / festa privata"** che porta a #festa (gli eventi in programma si prenotano dalle loro card: modo `evento` nascosto, con quel pulsante evidenziato); nel modulo festa "Standing dinner" al posto di "Cena seduta"; in fondo al modulo festa riquadro grande **"Richieste particolari"** (esempi: metà degli ospiti arriva alle 22 e l'altra metà a mezzanotte · il DJ lo portiamo noi · il catering lo facciamo noi), nel messaggio come "📝 Richieste particolari". La chinoise gli piace così.
- **Sito vero (`index.html`):** "Cena" tolta dal Tavolo il 17.12 (confermato da Jacopo).
- **Fase 2 (proposta):** pannello eventi con calendario delle date libere, conferma con un tocco e link di pagamento dell'acconto (TWINT/carta), promemoria automatici.
- **Altre idee di Jacopo (16.12), da proporre:** regalo di compleanno (data di nascita nell'account del QR → messaggio il giorno prima + buono nell'account); messaggi quando si passa vicino (sito: impossibile; app vera o tessera Apple/Google Wallet); "torna a trovarci" basato sulle visite (non sui passaggi); newsletter/e-mail promozionali con consenso (UWG art. 3 cpv. 1 lett. o).

## 15. Fedeltà: la visione di Jacopo (16.12.2026)
Idea sua, non richiesta dal cliente; i numeri sono esempi suoi, li decide lo Spuntino.
- Account con consenso a notifiche ed e-mail promozionali.
- Tessera nel Wallet: ogni 10 caffè l'11° gratis; piatto del giorno: ogni 10 l'11° gratis, oppure ogni 5 il 6° al 50%.
- Regalo di compleanno = il piatto che il cliente ordina di più (porta amici); agli amici 10%, oppure 10–20% sul conto.
- Wallet + posizione quando passa vicino ("una volta su 4").
- Una settimana prima del compleanno: invito a festeggiare allo Spuntino con sconto sulla festa (es. 1000 → 950/900/850).
- Statistiche: chi è tornato e se grazie alle promo, per capire quali promo funzionano e quando.
- Promo per il cliente più fedele / che spende di più.
- Regalo personalizzato dallo storico: es. 7 caffè + 3 poke composte → "la tua poke ti aspetta gratis".

**Fatti verificati (16.12):** iPhone: quando la tessera viene aggiornata, un campo con `changeMessage` fa comparire un messaggio sulla schermata di blocco (senza app). Google Wallet: messaggi con notifica (`TEXT_AND_NOTIFY`), max 3 per tessera ogni 24 h. Notifiche "vicino al locale": iPhone sì (il telefono decide quando); Google le annuncia ma i servizi che le usano le danno come non affidabili e senza testo personalizzato. I passaggi davanti al locale non si possono contare.

**Proposte mandate a Jacopo (16.12):** timbri registrati scansionando la tessera alla cassa o in automatico con gli ordini QR; posizione attiva solo quando c'è un premio pronto; regalo di compleanno valido una finestra di giorni (weekend chiuso), al tavolo, data di nascita solo giorno e mese; amici: 10% su tutto il conto (più semplice alla cassa); invito alla festa ~4 settimane prima + promemoria 1 settimana prima, meglio un regalo (brindisi o torta offerti) che uno sconto in %; clienti top premiati in privato (tessera "Gold"), niente classifiche pubbliche; statistiche per promo con 1 cliente su 10 che non la riceve (gruppo di confronto); consensi separati e non pre-spuntati. Costruita nella demo il 17.12 (vedi §16).

## 16. Tessera fedeltà nella demo ordini (17.12.2026)
Scheda **🎟️ Fedeltà** nuova + tessera nel lato Cliente (`demo-ordini/index.html`, sezione "FEDELTÀ").
- **Come arrivano i timbri (punto che Jacopo voleva pensato bene):** il cliente da solo non può mai darsi un timbro. (1) Ordine col QR fatto con la tessera → timbri quando il conto è pagato. (2) Conto incassato dal cameriere → "Il cliente ha la tessera? Scansiona"; i timbri seguono i piatti pagati, anche con "Solo i piatti scelti" o "In parti uguali" (es. 4 espresso ÷2 → 2+2). (3) Banco: tablet con fotocamera, il cliente avvicina la tessera, il barista tocca ☕ +1 / 🍽️ +1. Premi e regali li segna come usati il personale (o l'ordine QR che li contiene). Protezioni: ogni timbro registrato con ora e provenienza, massimo timbri/giorno dal banco (6), "ultimo timbro X min fa", annulla l'ultimo, ricerca per nome se manca il telefono (attivabile). Scartati: QR adesivo da scansionare da soli (con una foto timbri infiniti), riconoscimento carta di pagamento.
- **Cliente:** invito "Ogni 10 caffè, uno è offerto"; iscrizione con nome, telefono (SMS nella versione vera), e-mail facoltativa, compleanno solo giorno+mese, due consensi separati non spuntati (notifiche tessera, e-mail); timbro di benvenuto; tessera stile Wallet (timbri con il cerchio a pennello oro, QR, Gold); "Pronti per te" con premi/regali da aggiungere all'ordine (righe a prezzo 0, niente modifica/quantità); notifiche simulate solo per premi, regali, compleanno, inviti (niente notifica per ogni timbro); "Demo: passo davanti allo Spuntino" → schermata di blocco solo se c'è un premio/regalo pronto. Trilingue IT/EN/DE.
- **Conto:** riquadro tessera (dall'ordine QR o scansionata), anteprima timbri, sconto compleanno −10% su tutto il conto (una volta l'anno, registrato come pagamento 'disc', escluso dall'incasso).
- **Bar → Regali:** su misura dallo storico ("La tua poke ti aspetta", piatto preferito), compleanni con timeline (invito 4 settimane prima, promemoria 1 settimana prima, regalo ±7 giorni; il regalo segue il piatto preferito), "Ci manchi" dopo 30 giorni, clienti migliori in privato (Gold + preferito).
- **Bar → Statistiche (esempio, numeri fissi):** promo con gruppo di confronto (1 su 10 non la riceve), quando mandarle / quando le usano, compleanni, timbri e premi, clienti migliori, conteggi veri della demo.
- **Bar → Regole:** caffè 10+1, PDG 5→6° a metà (≈8,3%) o 10→11° gratis (≈9,1%), benvenuto, finestra compleanno, sconto amici, settimane invito, posizione, % confronto, max timbri/giorno, ricerca per nome; "Azzera la demo della tessera".
- Clienti di esempio: Giulia (compleanno tra 4 giorni, 7/10), Marco (9/10, poke salmone fresco/avocado/mango), Sara (caffè offerto pronto), Luca (4/5 PDG), Elena (34 giorni senza visite), Davide (58 visite, top). Date relative a oggi.
- `bozza-eventi.html?festa=compleanno#festa` apre il modulo festa con "Compleanno" già scelto (link dall'invito nella tessera).
- Per la versione vera: tessere Apple/Google Wallet (account sviluppatore Apple o piattaforma esterna), notifiche via aggiornamento della tessera (iPhone) e messaggi Google (max 3/24h).

## 17. Guida, pagamento dal QR, mancia, recensione (17.12.2026)
- Jacopo: la demo era troppo confusa da spiegare al proprietario → pulsante **❓ Guida** in alto (la demo in breve: 5 parti + "prova tutto in 2 minuti") e in cima a ogni scheda un riquadro **ℹ️ Come funziona** (cosa vede, passi numerati, "perché serve al locale"; si chiude e resta chiuso). Lato cliente: "ℹ️ Come funziona" nella barra demo.
- **Pagare dal QR** ("Conto del tavolo" → "Paga dal telefono"): prima "Vuoi lasciare una mancia oggi?" 5/10/15%/No grazie (stile McDonald's, solo la domanda), poi TWINT o carta (simulato). Il conto si chiude, i timbri vanno alla tessera; le mance compaiono in "Fine servizio" (mance dal QR, per il personale). La cucina tiene il ticket anche se il cliente ha già pagato.
- **Recensione Google**: dopo il primo pagamento dal QR "Ti è piaciuto?"; "Più tardi" → richiesta di nuovo dopo 3 pagamenti, al massimo 2 promemoria; "L'ho già lasciata" ferma tutto. Si chiede a tutti allo stesso modo e senza regali in cambio (regole Google: niente filtri sui soli contenti, niente incentivi). Link demo = ricerca Google Maps; versione vera = link diretto "scrivi recensione" della scheda.
- Pulsante **🎟️** sempre visibile in alto sul telefono del cliente (apre tessera/iscrizione).
- **Da fare dopo (chiesto da Jacopo):** grafica vera della tessera fedeltà del cliente.

## 18. Piatto finito dopo l'ordine + spiegazioni complete (17.12.2026)
- **Cucina:** pulsante "Finito" accanto a ogni piatto del ticket → il piatto sparisce subito dal QR (va negli esauriti), lo chef sceglie fino a 3 alternative e può spuntare "offriamo un caffè per scusarci".
- **Ordine dal QR:** in cima allo stato dell'ordine del cliente: "Ci dispiace, X è appena finito" → alternative (con prezzo), "Scelgo altro dal menu", "Toglilo dall'ordine". Il conto si aggiorna da solo; il sostituto arriva in cucina con "al posto di X" e MODIFICATO. Con la tessera il caffè di scuse finisce nei regali.
- **Cameriere:** se l'ordine l'ha preso lui → avviso rosso subito in "Da portare" (suono e vibrazione); se è del QR → riga tratteggiata "il cliente sta scegliendo" con il conto alla rovescia, dopo 2 minuti senza risposta diventa rossa ("passa al tavolo"). "Al tavolo / Vado io" apre le alternative già pronte e segna la scelta.
- Da decidere con lo Spuntino: piatto finito a preparazione iniziata → meglio sempre il cameriere.
- **Spiegazioni:** ogni scheda ha "ℹ️ Come funziona" con "Cosa c'è qui" (tutte le funzioni della scheda, una riga ciascuna), "Prova così" e "Perché serve al locale". Guida generale aggiornata con il piatto finito.
- 17.12: corretto errore (commento che troncava la riga della cucina nella versione pubblicata alle 11:15 circa).

## 19. Demo semplice (17.12.2026 sera)
- `demo-ordini/semplice.html`: la versione del 12.12 (prima della tessera) per il primo incontro: Cliente (tavolo + asporto), Cameriere, Bar, Cucina. Tolte statistiche e accesso/piatti salvati; memoria separata (chiavi `sps_`). Niente tessera, mance, recensioni, piatto finito, guide. Idea di Jacopo: prima la semplice, poi la completa come "una cosa in più".
- Prossimo: grafica della tessera Wallet (opzioni + prompt ChatGPT).

## 20. Grafica della tessera (18.12.2026)
- Jacopo ha scelto la **5A**: fondo marrone caffè, nella fascia il logo rotondo (cerchio a pennello) a sinistra e 10 tazzine viste dall'alto (piene con la schiuma = timbri), piatto del giorno come campo sotto, QR piccolo con nome e numero accanto. Con il premio pronto: tutte piene + "il prossimo lo offriamo noi". QR confermato (serve al banco; senza: numero/telefono o NFC, peggiori).
- Scartate: vintage, nero e oro, Gennaro (sfondi fatti da Jacopo con ChatGPT), scontrino, rosso mattone (5C = tazzine sul rosso, alternativa).
- Messa nella demo completa (passHTML).
