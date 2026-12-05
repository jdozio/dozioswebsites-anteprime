# UVARARA — dossier completo (passaggio a nuova chat)

> Leggi tutto questo file prima di fare qualsiasi cosa su Uvarara.
> Contiene tutto quello che è stato fatto, deciso e studiato.
> Aggiornato al 4.12.2026.

## 0. Come lavorare (regole di Jacopo, valgono sempre)

### Chi è Jacopo e dove si lavora
- Jacopo Dozio vende siti web a piccole attività.
- Le anteprime stanno nel repo `jdozio/dozioswebsites-anteprime` e sono pubblicate su GitHub Pages: https://jdozio.github.io/dozioswebsites-anteprime/<cartella>/
- Con Jacopo si parla in italiano. I messaggi ai clienti vanno firmati "Jacopo Dozio", con tono formale e umano.

### Contenuti
- **Mai dati inventati.** Prezzi solo se pubblicati dal cliente. Per tutto ciò che non è certo, va scritto che è da confermare.
- **Foto:**
  - niente foto personali di titolari o dipendenti, salvo che Jacopo le fornisca apposta;
  - niente minori;
  - ogni foto deve corrispondere alla sua didascalia.
- **Livello di qualità:** quello dei siti Jungle, LEFTY e Antonioli. Ogni sito ha un elemento firma.
- Jacopo chiede sempre di studiare i migliori siti del settore e di prendere da lì.
- Controllare sempre su mobile e desktop.

### Modo di lavorare
- Chiedere quando una richiesta è ambigua.
- **Attenzione ai crediti.** Le modifiche piccole vanno fatte al volo, limitate a quello che chiede.
- **Le immagini di Jacopo e dei clienti NON vanno mai ritagliate, allungate, sfocate o ritoccate senza dirglielo PRIMA e lasciar decidere lui.** Lavora con clienti veri.
- Le cose da salvare o inoltrare vanno messe online (pagine nel repo), oltre che allegate: da telefono gli allegati della chat non si possono salvare.

### Tecnica
- **Deploy:**
  - `git pull -q --rebase origin main` prima di ogni push;
  - attendere il deploy con `gh run list`;
  - in fondo al commit vanno le righe di attribuzione indicate dalla chat.
- **Rete:** il container non raggiunge internet. Download e font passano dai workflow GitHub Actions del repo, lanciati con `gh api -X POST repos/jdozio/dozioswebsites-anteprime/actions/workflows/<file>/dispatches --input file.json`:
  - `grab.yml` (input `pages`, `dir`): scarica HTML e immagini in `_fetch/<dir>/{pages,img,css}`. È il modo per leggere uvarara.ch;
  - `fetch.yml` (input `urls`, `dir`, `pages`): scarica URL singoli;
  - `cutout.yml` (input `items` "nome|url"): scontorno rembg in `_fetch/cut/`;
  - `inpaint.yml` (input `img`, `mask`, `out`): LaMa, per togliere oggetti. La maschera è bianca dove si toglie.
  - Dopo l'uso, cancellare `_fetch/`.
- **WebFetch** su uvarara.ch è bloccato: usare `grab.yml`.
- **Struttura del loro sito (Dataforce):**
  - immagine grande del prodotto: `/wsshop/Uvarara/pict/<nome>.jpg`, circa 750 px su fondo bianco;
  - miniature: `/wsshop/Uvarara/thumbs/380/…`.
- **Test in locale:**
  - `python3 -m http.server 8766` dalla radice del repo, poi screenshot con Playwright a 1440×900 e 390×844;
  - bloccare fonts.googleapis.com;
  - font locali: Cormorant Garamond e Jost in `~/.fonts`. Se mancano, scaricarli con `fetch.yml` da `raw.githubusercontent.com/google/fonts/main/ofl/...`.

## 1. Il cliente

### Dati dell'azienda
- **Ragione sociale:** Uvarara SA, "Vini rari". Via Ponteggia 21, CH-6814 Cadempino.
- **Contatti:**
  - telefono +41 91 940 19 87, che è anche il telefono dello shop online;
  - info@uvarara.ch, jobs@uvarara.ch;
  - IG @uvarara_sa, FB UvararaSA.
- **Orari d'ufficio:** lunedì–venerdì 8.30–12.00 e 13.30–17.00. Sabato e domenica chiuso.
- **Registro di commercio:** CH-514.3.006.716-2. **IVA:** CHE-102.122.028.
- **Fondatore:** Romolo (vedi la lettera in "Chi siamo"). Più di 70 cantine, più di 500 etichette.
  - **Francia:** Bordeaux, Borgogna, Alsazia, Châteauneuf-du-Pape, piccoli produttori di Champagne.
  - **Italia:** Toscana, Piemonte, poi Lombardia, Marche, Veneto, Trentino-Alto Adige, Friuli-Venezia Giulia.
  - **Svizzera:** piccoli produttori del Ticino.
- **Clienti:** appassionati, ristoratori (Horeca) e commercianti. Molti clienti privati sono adulti e anziani che trovano il sito attuale confuso.
- **Team:**
  - Angelica Kastrisianaki e Tiziana Risi: rappresentanti;
  - Sandra Briccola: responsabile amministrazione interna;
  - Luana Baggio: amministrazione e servizio clienti;
  - Sari Verzino: marketing e sviluppo aziendale;
  - Christian Candolfi: responsabile logistica e magazzino.
- **Offerta di lavoro:** consulente di vendita vini, servizio esterno Horeca, Svizzera tedesca, 100%, con auto aziendale.

### Condizioni commerciali (dalle loro CG del 08.06.2022)
- **Spedizione:**
  - CHF 15 sotto CHF 300, gratuita sopra;
  - consegna in 1–6 giorni lavorativi;
  - solo Svizzera e Liechtenstein.
- **Pagamento:** Mastercard, Visa, PostFinance Card, TWINT. Con SSL.
- **Sconti quantità:**
  - 5% da CHF 500 a 1'000;
  - 7% da 1'001 a 2'000;
  - 10% da 2'001 a 7'000;
  - 12% oltre 7'001.
  - Lo sconto si calcola sull'importo IVA esclusa.
  - Non vale per: articoli in promozione, vini svizzeri, Bartolo Mascarello, Giacomo Conterno, Châteauneuf-du-Pape Blanc di Jérôme Gradassi, Nervi di Conterno Gattinara Vigna Molsino e Valferana, Vincent Dancer, Il Marroneto.
- **Età:** vendita solo a maggiorenni. Danni da segnalare entro 5 giorni lavorativi.

### Il sito attuale (uvarara.ch, piattaforma Dataforce)
- **Menu:**
  - Chi siamo (Team, Lavora con noi);
  - Vini (Bollicine, Rossi, Bianchi, Rosé);
  - Selezioni Uvarara (Racconti di Vigna, Christmas Box);
  - Alimentari (pasta Paolo Petrilli);
  - Accessori (bicchieri Nervi di Conterno);
  - Produttori;
  - IT/DE, account, carrello, ricerca.
- **Numeri:** 966 prodotti in 33 pagine. Bollicine 141.
- **Problemi trovati:**
  - 10 filtri tecnici con nomi tipo "07. Vitigno" e "10. Certificazione Biologica", e liste lunghissime;
  - numero d'articolo e "(/unit)" in vista;
  - fondo bianco piatto, poca emozione;
  - testi con accenti rotti in alcune pagine.
- **Scheda prodotto:** campi Vitigni, Età viti, Vinificazione, Affinamento, Dosaggio, Agricoltura, Formato, Grado, Denominazione, più un testo sul produttore.
- **Promozione "Racconti di Vigna":** "Due interpretazioni della Champagne", Guiborat e Nicolas Maillart, 13 prodotti scontati tra il 12 e il 13%.
- **Dataforce** gestisce lo shop. Dalla chiamata col cliente: loro NON possono modificare come viene mostrato un prodotto né il carrello. Il cliente ha chiesto se si può mettere un nuovo "vestito" grafico sopra il sistema Dataforce, e la risposta è sì, ma va concordato con Dataforce.

## 2. Primo progetto: Lucky Christmas Box (novembre 2026)

**Cartella:** `uvarara-christmas/`
Link: https://jdozio.github.io/dozioswebsites-anteprime/uvarara-christmas/

### Richiesta di Jacopo
Migliorare la pagina "Tenta la fortuna / Christmas Box": l'immagine era molto brutta e il carrello confuso. Le box sono tre da CHF 149, i clienti sono adulti, la pagina doveva essere facile.

### Cosa è stato fatto
- **Pagina unica bilingue IT/DE**, con il selettore lingua accanto al carrello (richiesta di Jacopo):
  - attributi `data-it`/`data-de`, `?lang=`, localStorage `uv-lang`;
  - `de/index.html` rimanda a `?lang=de`.
- **Contenuti:**
  - 3 box da CHF 149, IVA e spedizione incluse, 99 box in totale;
  - dal 16.11 al 16.12.2026, con conto alla rovescia;
  - estrazione e spedizione il 17.12.2026;
  - regolamento in breve.
- **Box:**
  - Box 1 (art. 4781): François Secondé Sermiers 1er Cru Blanc de Blancs, Pinson Chablis 1er Cru Montmain 2021, Fenocchio Barolo 2019;
  - Box 2 (art. 4782): Guiborat Téthys.22, Vincent Dancer Bourgogne Blanc Bio 2023, Château Les Trois Croix Villa Marie 2014;
  - Box 3 (art. 4783): François Secondé Intégral Zéro Dosage, Möhr-Niggli Chardonnay 2022, Domaine Jérôme Gradassi Châteauneuf-du-Pape 2023.
- **Premi:**
  - 1° Giacomo Conterno, Barolo Riserva Monfortino 2019, valore CHF 762 (100 Parker, 98 Suckling);
  - 2° Arnoux-Lachaux, Nuits-Saint-Georges 1er Cru Clos des Corvées Pagets 2018, valore CHF 379 (94 Parker);
  - 3° Il Marroneto, Brunello Madonna delle Grazie 2020, valore CHF 325 (99 Suckling, 98 Parker).
- **Bottiglie:**
  - prima scontornate con flood-fill;
  - Jacopo ha detto che le box 2 e 3 avevano ancora piedistalli e bordi tagliati male, quindi sono state rifatte con rembg;
  - alcune sostituite con foto prese dal web: Guiborat da xtrawine, Gradassi da vervewine (sulla foto c'è l'annata 2016);
  - i tre premi e la box 1 andavano già bene.
- **Banner:**
  - `banner.html` (IT) e `de/banner.html`;
  - immagini `banner-natale-desktop/mobile.jpg` e `banner-weihnachten-desktop/mobile.jpg`;
  - sfondo `sfondo-natale.jpg`, un bokeh verde generato, perché la foto della cantina era già usata in un loro banner e sarebbe sembrata ripetitiva.
- **Carrello:**
  - demo con toast, barra fissa `#cartbar` e indicazione "nel carrello";
  - `carrello-snippet.html`: codice da incollare sul sito vero, che ascolta `a[data-itemtype="cart"]` e porta a `/basket/` (`/de/basket/` in tedesco). Il selettore del conteggio è ancora da verificare.
- **Immagini:** `uvarara-christmas/img/` (b1-*, b2-*, b3-*, monfortino, arnoux, marroneto, logo-faccia, sfondo, banner).

### Chiamata col cliente
Jacopo ha preparato le domande in italiano. Dalla chiamata è emerso il limite di Dataforce (vedi sopra).

**Le tre strade consigliate:**
1. solo la pagina e il banner;
2. pagina, banner e lo snippet del carrello (consigliata per Natale);
3. ridisegno completo con Dataforce, a gennaio.

Jacopo ha avuto un messaggio WhatsApp con tre domande per Dataforce e un promemoria per il lunedì successivo. La risposta di Dataforce era ancora in attesa.

## 3. Secondo progetto: riprogettazione completa del sito (4.12.2026)

**Cartella:** `uvarara/`
Link: https://jdozio.github.io/dozioswebsites-anteprime/uvarara/

### Richiesta di Jacopo (in sintesi)
Ridisegnare tutto il sito, studiando i migliori siti del vino (Valdo, Mezzacorona…), e andare oltre:
- elegante, professionale, non "fondo bianco con i vini uno per uno e sconti normali";
- usare SOLO le loro cose: testi, immagini migliori alla qualità migliore, tutto quello che dicono;
- facile da usare, perché molti clienti fanno fatica.

### Risposte di Jacopo alle domande
- **Catalogo:** selezione rappresentativa, non tutto.
- **Dataforce:** per ora solo cose fattibili su Dataforce. Alla fine vanno date tutte le domande da fare a Dataforce.
- **Lingua:** solo italiano per la bozza.
- **Christmas Box:** integrata e ridisegnata nel nuovo sito.

### Studio dei riferimenti
- **Valdo (valdo.com):**
  - menu chiaro: Vini, Cantine, Valdobbiadene, Il Prosecco, Hospitality, Blog;
  - schede con il nome dello stile ben in vista, per confrontare facilmente;
  - descrizioni delle collezioni scritte come guida (stile, occasione, abbinamento);
  - magazine "Perlage".
- **Wilson Daniels** (importatore, premiato ai w3 Awards 2025):
  - parla a due pubblici, appassionati e professionisti;
  - impostazione editoriale, ogni cantina presentata con un suo stile.
- **Cosa ne è venuto:**
  - Racconti di Vigna diventa il magazine;
  - c'è una sezione per ristoratori e commercianti;
  - i produttori sono al centro;
  - foto grandi e scure, tipo cantina, con il crema dove si fa shopping.

### Design
- **Palette:**
  - notte #14100e e #1d1815;
  - inchiostro #231d1a;
  - crema #f3ede3, carta #faf7f1, scheda #f4efe6;
  - rosso grappolo #a50d3b e #7d0a2c (dal logo);
  - oro #e0bf8f e #d9b98a.
- **Font:** Cormorant Garamond per i titoli, Jost per il testo. Testo base 18 px e bottoni grandi (52 px), perché i clienti sono più anziani.
- **Logo:** la loro "faccia" (capsula grigia, sopracciglia, naso, grappolo 4-3-2-1 rosso), ridisegnata in SVG identica, più il nome UVARARA con VINI RARI sotto.
- **Elemento firma:**
  - il grappolo di 10 acini che si compone nell'hero, ripreso come icona;
  - un riflesso di luce che attraversa la foto "vini con riflessi".
- **Bottiglie:**
  - le immagini originali (750 px su fondo bianco) stanno su schede color crema, con `mix-blend-mode:multiply`;
  - il file non è modificato.
  - È stato proposto a Jacopo di scontornarle: decide lui.

### File
- **Pagine:**
  - `index.html`;
  - `vini.html` (filtri: tipo, paese, prezzo, in promozione, bio; ordinamento; ricerca; parametri `?t= ?p= ?promo=1 ?q=`);
  - `vino.html?sku=`;
  - `produttori.html`;
  - `racconti.html`;
  - `natale.html`;
  - `chi-siamo.html`;
  - `servizio.html`.
- **`assets/site.css`:** tutto lo stile comune.
- **`assets/site.js`:**
  - inietta barra bozza, topbar, header con mega menu, menu mobile, ricerca, carrello a cassetto, toast e footer;
  - carrello demo in localStorage `uv-cart`, con la barra della spedizione gratuita e il prossimo sconto;
  - "Vai alla cassa" = avviso demo (sul sito vero va a `/basket/` di Dataforce).
- **`assets/data.js` (`window.VINI`):**
  - 23 vini veri, più le 3 box (kind `box`, escluse dal catalogo) e il bicchiere Symphony (kind `acc`);
  - campi: sku, kind, name, sub, vint, origin, producer, price, old, disc, avail, grape, age, vinif, aff, dos, agri, alc, pblurb, img, url.
  - In promozione: 1060-SP01 (41, invece di 47), 4341-SP01 (42 / 48), 3691-SP01 (64 / 72.50).
- **`assets/produttori.js` (`window.PRODUTTORI`):** 62 cantine con nome, foto, origine e link.
  - Esclusa la foto di Andrea Felici, perché ci sono bambini.
  - Esclusa la voce "Uvarara".
- **Immagini:**
  - `img/vini/<sku>.webp`: le loro pict, convertite senza ritagli;
  - `img/prod/<slug>.webp`: le foto dei produttori dalla pagina Produttori;
  - `img/natale/`: copiate da uvarara-christmas;
  - foto grandi, solo ridimensionate a 2400 px: vini-riflessi, montchenot-cantina, cantina-produttore, vigna-autunno, botti, vite-antica, champagne-vigne, chardonnay, cantina-bottiglie, racconti-banner, logo-faccia.
  - Non c'è nessuna foto di Romolo.

### Vini della selezione (sku)
- **Bollicine:** 1060-SP01, 4341-SP01, 3691-SP01, 1002-SP01, 4438-SP01, 3866-SP02.
- **Rossi:** 3923-RO01, 3641-RO01, 4316-RO01, 4055-RO01, 3611-RO01, 4361-RO01, 4103-RO01, 4607-RO01.
- **Bianchi:** 4588-BI01, 3913-BI01, 3907-BI01, 3316-BI01, 3900-BI01, 4354-BI01, 4373-BI01.
- **Rosati:** 4149-RO02, 3836-RO02.

### Domande da fare a Dataforce (consegnate a Jacopo)
1. Si può cambiare l'HTML/CSS di testata, piè di pagina e home, o solo caricare banner e testi?
2. Categorie e scheda prodotto si possono ridisegnare (layout, filtri, ordine delle informazioni) o solo nei colori e caratteri?
3. I filtri si possono ridurre e rinominare?
4. Il mini-carrello si può trasformare in un pannello laterale, con la barra della spedizione gratuita?
5. Si possono creare pagine libere tipo blog e pagine dei produttori?
6. Si possono caricare font propri e JavaScript personalizzato?
7. Chi fa il lavoro, con che tempi e costi? Esiste un ambiente di prova?
8. La versione tedesca si genera dallo stesso modello?

## 4. Prossimi passi
- Aspettare il feedback del cliente sulla bozza e le risposte di Dataforce, poi adattare.
- Se richiesto:
  - versione tedesca;
  - bottiglie scontornate, solo dopo il sì di Jacopo;
  - più vini nel catalogo;
  - pagine dei singoli produttori.
- Per la messa online servono i dettagli tecnici da Dataforce.

## 5. Immagini (4.12.2026)
- **Foto approvate:** `uvarara/foto-approvate/` (originali PNG + pagina `index.html`). Online: https://jdozio.github.io/dozioswebsites-anteprime/uvarara/foto-approvate/. Ci vanno SOLO le foto approvate da Jacopo.
- **Versioni per il sito:** `uvarara/img/tessere/*.webp` (solo conversione, nessun ritaglio).
- **Le 6 tessere della home** usano le immagini generate con ChatGPT. Su mobile le tessere sono 2:3 e le immagini sono allineate in alto.
- **Come si generano:** prompt in inglese su `uvarara/studio-immagini.html`; si allega sempre `uvarara/studio/riferimento-stile-uvarara.jpg` (la loro foto "vini con riflessi"). Regole: niente etichette leggibili, la parte bassa scura per il titolo, dettagli ravvicinati (le scene intere sembrano finte). Lo stesso blocco di stile vale per i futuri post Instagram.
- **Testate del catalogo** (`vini.html`, foto loro, stile diverso dalle tessere): Rossi = `vini-riflessi.webp` (prima era vite-antica, con uva bianca); le altre sono invariate.

## 6. Prova animazione 3D (5.12.2026)
- **Pagina:** `uvarara/prova-3d/`, separata dal sito. 220 fotogrammi webp in `prova-3d/hd/` (1920, computer) e `prova-3d/sd/` (1280, telefono); originali PNG in `~/Desktop/uvarara-3d/frames-hd`, renderizzati in Blender sul Mac di Jacopo (`~/Desktop/uvarara-3d/bottiglia-borgogna.blend`).
- **Animazione:** bottiglia di Borgogna senza scritte, inclinata con il collo verso il basso a sinistra (riferimento ChatGPT approvato). Un giro completo legato allo scroll, con un nastro di garza di cotone bordeaux che si avvolge senza toccare la bottiglia. Scroll ammorbidito, lento ed elegante.
- **Testi:** a metà giro il titolo in alto a sinistra, verso la fine la storia e i bottoni in basso a destra, per ultimi i numeri. Poi la scena sfuma nel sito.
- **Fatto (5.12):** logo con grappolo sull'etichetta, render 1920×1080 GPU, nastro sfilacciato ai due capi, testi presto (pubblico anziano). Finale ancora da decidere.
- **In home (5.12):** la parte in alto di `index.html` è ora la scena 3D (`section.h3d`), con gli stessi testi e bottoni di prima. Usa i fotogrammi di `prova-3d/hd` e `prova-3d/sd`: non cancellare quelle cartelle. Finale: la scena scorre via normalmente, senza oscuramento. Con le animazioni disattivate si vede la bottiglia ferma con il nastro e tutti i testi. Il cliente potrebbe non volere una bottiglia "Uvarara", perché non hanno un vino col loro marchio: da chiarire.
- **Posizioni della bottiglia (5.12, scelte da Jacopo con `?sposta`)** in `index.html` → `POS`: computer, mezzo (finestra a metà), stretto (finestra stretta), telefono, basso e basso2 (finestre piccole del computer: niente storia né bottoni), girato (telefono orizzontale = finestra in un quarto di schermo; 4 paesi in alto a destra, 500+ in basso a destra, 70+ in basso a sinistra). Per ritoccarne una: aprire `?sposta`, premere Copia e cambiare solo quella chiave.

## 7. Modulo Instagram (5.12.2026)
- Piano per il cliente: Docs "Uvarara · Piano Instagram" (https://claude.ai/artifact/VZTmnbAF3svrChM51wRida). Ritmo: 5 storie/settimana a rubriche fisse, 4 post/mese (2 reel), 4-6 storie extra. Dopo un mese si guardano i numeri e si corregge.
- Jacopo ha mandato 1 post ("Vendita promozionale di fine stock") e 2 reel promo (Christmas Box): solo grafiche montate, verde/rosso natalizio, testi lunghi, stili diversi tra loro. Secondo lui sono fatti male.
- Modulo: 6 modelli, ognuno in post 1080×1350 e storia 1080×1920. Output in `uvarara/social/` (pagina index), sorgente `_interno/uvarara/social-sorgenti/mk.py`. Rigenerare: copiare in /home/claude/ig, font Cormorant+Jost in ~/.fonts, `python3 mk.py out [nome...]` (primo argomento = cartella di uscita!).
  - Sistema: kicker Jost maiuscolo spaziato oro #d9b98a con grappolo; titolo Cormorant 500, parola chiave in corsivo #e0bf8f (su carta: uva #a50d3b); piè di pagina fisso con volto + UVARARA/VINI RARI e uvarara.ch; storie con 340px liberi in basso.
  - 01 Racconti di Vigna (foto: champagne-vigne, la stessa del racconto Maillart sul sito; cantina-produttore NON è Maillart, non usarla con il suo nome), 02 Appena arrivato (fondo carta, foto prodotto in multiply), 03 Promozione (rifà il Fine Stock, bollino uva con date), 04 Evento (dati di esempio), 05 Consiglio di Romolo, 06 Christmas Box (le 3 bottiglie sono i PREMI, non il contenuto).
  - I tagli delle foto per 4:5 e 9:16 sono provvisori: le immagini nuove vanno chieste a ChatGPT già nei due formati.
- Fondi ChatGPT (5.12) in `uvarara/img/ig/`: pietra, degustazione (4:5 e 9:16), natale (4:5 e 3:2, manca il 9:16: nella storia il 4:5 sta sotto la barra IG con sfumatura). Usati in 02, 04, 06. 02b = vecchia versione chiara. Bottiglia Chambolle scontornata da me (`img/ig/chambolle.png`); bottiglie con leggero calo luce/seppia per fondersi nella scena; Natale con riflesso sul tavolo.
- 5.12 correzioni: Chambolle riscontornata con il workflow cutout (rembg/birefnet, fondo pulito); bottiglie rilucidate in mk.py (`bottle()`: filtro SVG #tone che abbassa i bianchi da studio + gradienti multiply/screen mascherati con la bottiglia, luce da sinistra nella pietra, candele ai due lati a Natale). Le maschere CSS richiedono un server: rendering da `python3 -m http.server 8790` in /home/claude (vedi U in mk.py).
- 5.12 `uvarara/social/profilo.html`: finto profilo IG (telefono) con griglia di 12 post (nuovi modelli 07-11 in mk.py), 6 storie in evidenza, storie di oggi (tocca il logo), apertura post. Seguiti 318 e date/eventi sono esempi; niente like inventati.
