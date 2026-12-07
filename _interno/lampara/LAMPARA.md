# La Lampara — Bellinzona (bozza, dic 2026)

Ristorante Pizzeria Grill La Lampara · Via Henri Guisan 3, 6500 Bellinzona · +41 91 826 21 36
Orari: lun–ven 07–24, sab–dom 10–24 · IG @ristorante_lalampara · FB LaLamparaBellinzona
Titolari "nuovo corso": José (A Coruña) e Roberto (Irpinia). Nessuna loro foto usata.
Sito attuale: lalampara.ch (WordPress/Divi). Jacopo: "troppo semplice per il loro concept".

## Versione 4 (7 dic 2026, sera) — pizza "da spot"
- Pizza: scena composta dal vivo nel browser (assets/pizza-spot.js + assets/forno.css), livelli in pz2/ (scena.json = posizioni).
  Fonti: _interno/lampara/gpt2 (11 immagini ChatGPT: impasto, pomodoro, cotta, margherita, mozzarella cruda, basilico, fusa, fiamme, braci, fumo, pala), ingrandite x4 con Real-ESRGAN (gpt2hd, workflow upscale.yml).
  Rigenerare i livelli: python3 _interno/lampara/pz2-prep.py <gpt2hd> <uscita> (le misure si leggono da gpt2).
  Rimossi i fotogrammi Blender (seq/). Pagina di prova: prova-pizza.html.
- Apertura: foto ChatGPT del lago di notte (foto/hero-lago*.webp).
- Jacopo preferiva come "sceneggiatura" la versione Blender col forno, ma ha scelto questa per tempo.

## Versione 3 (7 dic 2026, pomeriggio)
- Stile: legno scuro (img/legno.webp da D5 ulivo), ottone, cornici con ribattini, blu solo nella sezione A Coruña/Irpinia. File: assets/legno.css.
- Luce dell'apertura ferma sul fuoco della barca (tremola). Orologio della giornata a passi di 30 min.
- Pizza: sequenza di 110 fotogrammi renderizzati in Blender (EEVEE) sul Mac di Jacopo, legata allo scroll (seq/ desktop 1280x800, seq/s/ mobile 960x600).
  Scena: _interno/lampara/3d/build.py (eseguito in background: blender -b --factory-startup --python build.py -- <fotogrammi> 0 <res%>), cartella sul Mac ~/lampara-3d.
  Materiali dalle immagini ChatGPT in _interno/lampara/gpt (A cruda, B cotta, C lato, F/G forno, D1-D6 texture). A-base = A senza ingredienti; ritagli ingredienti cut_*.png.
  Storia: impasto → pomodoro che si stende → mozzarella e basilico cadono → il forno sale dal buio e si accende → la pala entra → cottura (A→B) → esce → il forno si sfoca, pizza cotta dall'alto.
- Rimosso il 3D three.js (pizza3d.js).

## Versione 2 (7 dic 2026) — dopo il feedback di Jacopo
- Jacopo: foto del locale di qualità troppo bassa, sito da rendere più ricco (animazioni, 3D). Gli piacevano: timone che gira, 'Vi teniamo un tavolo', rotta A Coruña/Irpinia, sezione griglia.
- Foto: tutte di prova da Unsplash (elenco in foto-unsplash.txt), avviso nel footer. Da sostituire con foto vere del locale.
- Nuovo: apertura con timone, hero barca con lampara (luce che segue il mouse), manifesto con parole che si accendono, giornata 07:00→24:00 fissata allo scroll (cielo che cambia, orologio, sole), collage cucina in parallax, piatti in scorrimento orizzontale, braci animate nella griglia, pizza 3D (three.js, assets/pizza3d.js) che si compone in 6 passi, bento 'Il mare, dentro', castello di Bellinzona.
- Librerie in vendor/: three 0.170, gsap 3.12.5 + ScrollTrigger, lenis 1.1.13.

## Anteprima (v1)
/lampara-bellinzona/ → index.html (home) + menu.html (carta completa)
- Elemento firma: la "lampara" — nell'hero la foto è al buio e una luce calda la illumina (segue il cursore, da sola va alla deriva); il timone del logo gira con lo scroll (header + pulsante torna-su con anello di avanzamento).
- Rotta "Due culture, una passione": A Coruña e Irpinia → Bellinzona (titolo dal video Galbani "Vie d'Italia").
- Prenotazione: giorno, ora, persone, sala/terrazza, nome, telefono, note → e-mail precompilata a lalampara@bluewin.ch + pulsante Chiama.
- Menu: dalla carta PDF 2019 (testo in carta-2019.txt), segnalato come bozza.
- Foto: dal loro sito (galleria) + IG loro e GastroTicino; solo ridimensionate in webp. Escluse le foto stock del sito (gnocchi, carne grigliata, pizza crudo).
- Generatore menu: le voci sono in /home/claude/build/mkmenu.py (non nel repo) → se serve modificare, editare direttamente menu.html.

## Da chiedere
- Carta e prezzi attuali (il PDF è del 2019) · menu del giorno/prezzo pranzo
- E-mail giusta: lalampara@bluewin.ch (ticino.ch) o rist.lampara@bluewin.ch (PDF)?
- Orari della cucina / pizza (oggi solo orari d'apertura) · giorno di chiusura?
- WhatsApp per prenotazioni? · foto professionali di piatti, griglia, sala piena
- Grafia: José o Josè (sul loro sito "Josè")
