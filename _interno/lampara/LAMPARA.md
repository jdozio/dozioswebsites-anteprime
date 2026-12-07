# La Lampara — Bellinzona (bozza, dic 2026)

Ristorante Pizzeria Grill La Lampara · Via Henri Guisan 3, 6500 Bellinzona · +41 91 826 21 36
Orari: lun–ven 07–24, sab–dom 10–24 · IG @ristorante_lalampara · FB LaLamparaBellinzona
Titolari "nuovo corso": José (A Coruña) e Roberto (Irpinia). Nessuna loro foto usata.
Sito attuale: lalampara.ch (WordPress/Divi). Jacopo: "troppo semplice per il loro concept".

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
