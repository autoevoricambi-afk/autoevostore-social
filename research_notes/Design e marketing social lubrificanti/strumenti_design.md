# Strumenti open source e skill per design e video social (AUTO EVO STORE)

Contesto: pipeline attuale in Python (PIL + ffmpeg, `tools/gen_v2.py`, `photo_lib.py`, `reel_lib.py`), programmazione via Metricool, foto prodotto ~470x980 px, repo pubblico. Ricerca svolta il 1/12/2026. Nota metodo: l'API GitHub era raggiungibile solo a tratti (rate limit / robots), quindi per alcuni repo le date di ultima attivita' mancano e sono segnate nei Gaps. Le stelle lette dalla pagina HTML e dall'API possono differire (cache).

## 1. Motori video/grafica "a codice" (Remotion, Revideo, Motion Canvas, MoviePy, Satori, Playwright)

### Takeaway
Remotion e' il piu' potente e il piu' attivo (con skill ufficiali per agenti), ma e' React/Node e ha licenza speciale; per un'attivita' fino a 3 persone e' gratis. Per una pipeline Python gia' funzionante, il guadagno maggiore a costo minimo viene da HTML+Playwright (screenshot) per le grafiche statiche, mentre MoviePy aggiunge poco rispetto a ffmpeg diretto.

### Cited Findings
- Remotion: "Make videos programmatically with React", ~70.9k stelle sulla pagina, 40.439 commit, licenza speciale che "requires obtaining a company license in some cases" — [GitHub remotion](https://github.com/remotion-dev/remotion)
- Remotion via API: 65.909 stelle, licenza NOASSERTION (non standard), ultimo push 2026-10-21, non archiviato (dato API, piu' basso della pagina: probabile cache) — [API GitHub](https://api.github.com/repos/remotion-dev/remotion)
- Licenza Remotion: gratis per individui e aziende "up to 3 people"; oltre serve Company License: Automators 0,01 $/render (minimo 100 $/mese), Creators 25 $/mese per postazione, Enterprise da 500 $/mese — [Remotion pricing](https://www.remotion.dev/docs/license/pricing.md)
- Remotion Agent Skills (remotion-dev/skills): 5.5k stelle, 92 commit; skill remotion-best-practices, -create, -markup, -render, -captions, -studio, -docs, -upgrade ecc.; installazione `npx skills add remotion-dev/skills`; utilizzabili da Claude Code — [GitHub remotion-dev/skills](https://github.com/remotion-dev/skills)
- remotion-dev/skills: 5.472 stelle, nessuna licenza dichiarata (license null), ultimo push 2026-10-19 — [API GitHub](https://api.github.com/repos/remotion-dev/skills)
- Revideo: "Create Videos with Code", motore TypeScript con API di render headless e player React, MIT, 4.1k stelle, 56 issue aperte; la pagina non mostra date di attivita' — [GitHub revideo](https://github.com/redotvideo/revideo)
- Motion Canvas: libreria TypeScript a generatori per animazioni vettoriali con editor live, MIT, 19.5k stelle — [GitHub motion-canvas](https://github.com/motion-canvas/motion-canvas)
- Motion Canvas: ultima release stabile v3.17.2 del 14/12/2024; pre-release v3.18.0-alpha.0 del 16/02/2025 — [Releases motion-canvas](https://github.com/motion-canvas/motion-canvas/releases)
- MoviePy: "Video editing with Python", MIT, 15.1k stelle; passato a v2.0 con "major breaking changes", v1 non piu' mantenuta — [GitHub moviepy](https://github.com/Zulko/moviepy)
- MoviePy via API: 15.234 stelle, ultimo push 2026-08-26 — [API GitHub](https://api.github.com/repos/Zulko/moviepy)
- Satori (Vercel): converte HTML/CSS (JSX) in SVG, MPL-2.0, 14.1k stelle; "not a complete CSS implementation"; ignora @font-face, @keyframes; niente display:table — [GitHub satori](https://github.com/vercel/satori)
- Satori ultima release 0.47.1 del 9/10/2026 — [Releases satori](https://github.com/vercel/satori/releases)
- html-to-image: genera immagini da un nodo DOM via canvas/SVG, MIT, 7.3k stelle; funziona nel browser (usa document, foreignObject) — [GitHub html-to-image](https://github.com/bubkoo/html-to-image)
- Pattern HTML + Playwright: template HTML riempito con i dati, `setContent` su una pagina headless riutilizzata, viewport = dimensione immagine, screenshot; l'autore stima <100 ms per immagine (stima, senza benchmark); un commento segnala fastidi con il sandbox di Chromium in Docker — [dev.to, Playwright OG images](https://dev.to/jonesrussell/generate-open-graph-images-with-playwright-and-an-html-template-5d8l)

### Inferences
- Remotion e' gratuito per AUTO EVO STORE solo se il team resta entro 3 persone (verificare). Richiede Node/React e Chromium: e' un secondo stack accanto a Python. Ha senso solo se si vogliono animazioni tipografiche molto piu' ricche di quelle ottenibili con ffmpeg (transizioni, kinetic type, sottotitoli animati parola per parola).
- Motion Canvas sembra fermo dal 2024/inizio 2025 (nessuna release stabile dopo dicembre 2024): non conviene adottarlo ora.
- Revideo: MIT (nessun problema di licenza come Remotion) ma attivita' non verificata; rischio di progetto abbandonato.
- MoviePy non aggiunge capacita' rispetto a `reel_lib.py` che usa gia' ffmpeg; la migrazione v1->v2 rompe il codice: "non adottare".
- Satori e' pensato per Node/edge (OG image); da Python e' scomodo e il CSS ridotto limita i layout. Playwright (Python) da' CSS completo, font da file locali (@font-face) e si integra nella pipeline esistente: e' il modo piu' economico per avere layout tipografici migliori (griglie, flexbox, ombre, testo che va a capo automaticamente) mantenendo PIL per i ritocchi.

### Gaps
- Data ultimo commit di Revideo e di Motion Canvas (branch) non leggibile: API in errore, pagina commit bloccata da robots.
- Licenza/stelle/attivita' di Playwright non verificate in questa sessione (progetto Microsoft notoriamente molto attivo, ma non citato qui con fonte).
- Versione minima di Remotion compatibile con le skill e requisiti hardware di render non verificati.

## 2. Template stile Bannerbear open source (Polotno, Templated e simili)

### Takeaway
Non esiste un "Bannerbear open source" maturo e adatto: Polotno non e' gratuito per uso commerciale e Templated e' un SaaS. Per noi il "template engine" piu' sensato resta il codice proprio (PIL o HTML+Playwright).

### Cited Findings
- Polotno SDK: la prova gratuita "may not be used for production, commercial use, or publicly accessible deployments"; dopo 30 giorni serve abbonamento; licenza per una sola applicazione/brand family; Polotno Studio ha una licenza separata — [Polotno license](https://polotno.com/license); [Studio license](https://polotno.com/legal/studio-license)
- Templated.io si presenta come alternativa (commerciale) a Bannerbear — [Templated vs Bannerbear](https://templated.io/alternative-to/bannerbear/)
- Esistono progetti dichiarati "open-source alternative to Bannerbear" come RendrKit, presentati su blog — [dev.to RendrKit](https://dev.to/mokyio/rendrkit-the-open-source-alternative-to-bannerbear-4in1)

### Inferences
- Polotno/Templated sono editor/API per terzi o SaaS a pagamento: per una sola azienda con generatore Python funzionante sono "non adottare".
- RendrKit e simili sono progetti piccoli e poco provati: non adottare senza ulteriori verifiche.

### Gaps
- Stelle, licenza e attivita' di RendrKit e di polotno-studio non verificate (fonti solo blog/pagine commerciali).
- Prezzo del Polotno SDK non letto (pagina pricing non consultata).

## 3. Skill Claude/agenti per design e marketing social

### Takeaway
Le collezioni di skill sono enormi e popolari, ma le piu' utili per noi sono testo/strategia (marketingskills: social, ad-creative, image, video; instagram-agent-skill: hook dei Reel, lint caption, caroselli). Vanno lette e adattate, non installate alla cieca, e non sostituiscono le regole gia' presenti (skill autoevo-instagram-it).

### Cited Findings
- anthropics/skills: 198.1k stelle; molte skill Apache 2.0; categorie Creative & Design, Development, Enterprise, Document skills; ogni skill e' una cartella con SKILL.md — [GitHub anthropics/skills](https://github.com/anthropics/skills)
- ComposioHQ/awesome-claude-skills: 78.5k stelle, Apache 2.0 per il repo ma licenze per skill diverse; elenca Canvas Design (PNG/PDF per poster), Image Enhancer, Theme Factory, Brand Guidelines, Slack GIF Creator, Instagram Automation (via Composio, richiede API key e agisce sugli account reali); molte skill di autori terzi senza audit — [GitHub awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)
- coreyhaines31/marketingskills: 60.2k stelle, MIT, 53 skill tra cui social (organico per Instagram/Facebook ecc.), ad-creative, image (generazione/ottimizzazione immagini), video, copywriting, content-strategy — [GitHub marketingskills](https://github.com/coreyhaines31/marketingskills)
- marketingskills via API: 60.828 stelle, ultimo push 2026-11-11 — [API GitHub](https://api.github.com/repos/coreyhaines31/marketingskills)
- Jakeschincariol/instagram-agent-skill: 8.8k stelle, MIT, solo 2 commit; 13 skill (/ig-reel hook da 26 formule e beat sheet, /ig-caption con anteprima del taglio "... altro", /ig-human, caroselli, storie, piano settimanale); nessuna API key; "Nothing gets posted until you say yes" — [GitHub instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
- Stessa fonte: lo scorer degli hook ha AUC 0,56 (0,50 = caso), testato su 74 YouTube Shorts e non su Reel; /ig-viral usa il browser dell'utente; il README avverte che raccolta automatizzata e automazione via browser violano i termini di Instagram — [GitHub instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill)
- Remotion skills (vedi sezione 1) includono remotion-captions per sottotitoli — [GitHub remotion-dev/skills](https://github.com/remotion-dev/skills)

### Inferences
- instagram-agent-skill: utile soprattutto /ig-caption (taglio "altro") e la checklist hook/caroselli; e' in inglese e va adattato all'italiano; il potere predittivo dichiarato e' quasi nullo, quindi usarlo come checklist, non come oracolo. Da evitare /ig-viral (scraping) per i rischi sui termini Instagram.
- marketingskills: buona fonte di framework (ad-creative, social) da leggere e copiare selettivamente nella nostra skill italiana; "installare" tutte le 53 skill aggiunge rumore.
- Skill Composio (Instagram Automation) duplicano Metricool e danno a un agente accesso diretto agli account: non adottare.
- Nella sessione sono gia' disponibili skill autoevo-instagram-it, video-making e frontend-design (osservazione dall'elenco skill della sessione, non da fonte web).

### Gaps
- Elenco esatto delle skill in anthropics/skills (pagina tree bloccata da robots), quindi canvas-design / brand-guidelines non confermati sul repo ufficiale (confermati solo come voci di awesome-claude-skills).
- Data ultimo commit di instagram-agent-skill non letta (API in errore).

## 4. Sottotitoli automatici, scontorno, upscaling delle foto (470x980 px)

### Takeaway
faster-whisper (MIT, timestamp per parola, CPU int8) e' la base migliore per sottotitoli parola-per-parola bruciati con ffmpeg; rembg e' maturo e attivo ma va scelto un modello con licenza commerciale libera (non bria-rmbg, che e' il default); Real-ESRGAN e' maturo ma fermo dal 2022 e su etichette con testo piccolo puo' inventare dettagli.

### Cited Findings
- faster-whisper: 26.2k stelle, MIT; "up to 4 times faster than openai/whisper"; benchmark CPU small fp32 2m37s vs 6m58s; `word_timestamps=True`; CPU `compute_type="int8"` (1477 MB RAM vs 2257 MB); `pip install faster-whisper`, Python >=3.9, non richiede ffmpeg (usa PyAV) — [GitHub faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- auto-subtitle (m1guelpf): genera e brucia sottotitoli con Whisper + ffmpeg, MIT, 2.3k stelle, solo 12 commit, 75 issue e 21 PR aperte — [GitHub auto-subtitle](https://github.com/m1guelpf/auto-subtitle)
- rembg: MIT, 25.3k stelle; modelli u2net, isnet-general-use, birefnet-general (anche lite), bria-rmbg (default); RMBG-2.0 di BRIA "requires a paid agreement for commercial use"; i pesi dei modelli hanno licenze proprie; `pip install "rembg[cpu,cli]"`, Python >=3.11,<3.14; immagine Docker CPU ~1.6 GB — [GitHub rembg](https://github.com/danielgatis/rembg)
- rembg via API: 25.590 stelle, ultimo push 2026-11-06 — [API GitHub](https://api.github.com/repos/danielgatis/rembg)
- Real-ESRGAN: BSD-3-Clause, 37.3k stelle, 138 commit, 589 issue aperte; eseguibili portatili ncnn-vulkan (Win/Linux/macOS, GPU Intel/AMD/Nvidia, senza CUDA/PyTorch) v0.2.5.0 con data 2022-04-24; modelli realesrgan-x4plus ecc.; face enhance via GFPGAN solo nello script Python — [GitHub Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN)

### Inferences
- I nostri Reel sono soprattutto testo a schermo + musica: Whisper serve solo se si aggiunge voce fuori campo. In quel caso faster-whisper + file ASS/drawtext in `reel_lib.py` basta; auto-subtitle e' poco mantenuto e usa openai/whisper (piu' lento): meglio scriversi 50 righe con faster-whisper.
- Le foto in `products/*.png` sono gia' ritagli: rembg serve solo per nuove foto Shopify con sfondo; usare `birefnet-general` o `isnet-general-use` e verificare la licenza dei pesi; evitare bria-rmbg (default) per uso commerciale.
- Upscaling 2x di foto 470x980 porta a ~940x1960, sufficiente per una storia 1080x1920; ma l'IA puo' alterare scritte delle etichette (sigle ACEA/omologazioni), che per noi sono dati da non falsare: usare Real-ESRGAN solo con controllo visivo, preferibilmente 2x e non 4x, oppure meglio riscaricare da Shopify la foto alla risoluzione massima disponibile. Sui server senza GPU l'eseguibile ncnn-vulkan potrebbe non girare (richiede Vulkan): da testare.

### Gaps
- Risoluzione originale delle immagini su Shopify (forse piu' alta dei 470x980 salvati) non verificata in questa ricerca.
- Licenze esatte dei pesi birefnet/isnet non lette.
- Nessun benchmark trovato di Real-ESRGAN su etichette con testo piccolo.

## 5. Classifica top 10 per AUTO EVO STORE

### Takeaway
Installare ora: poco e mirato (Playwright per layout HTML, faster-whisper solo se si usa la voce, rembg con modello a licenza libera, lettura/adattamento di instagram-agent-skill e marketingskills). Remotion + skill dopo, quando si vuole un salto di qualita' nell'animazione. Non adottare: Polotno, Templated, MoviePy, Motion Canvas, auto-subtitle, skill Composio.

### Cited Findings
1. **Playwright (Python) + template HTML** — ORA (prova). Layout con CSS completo, screenshot alla dimensione esatta, riuso pagina, <100 ms stimati — [dev.to](https://dev.to/jonesrussell/generate-open-graph-images-with-playwright-and-an-html-template-5d8l). Sforzo: basso-medio (Chromium ~ centinaia di MB). Rischio: sandbox Chromium in container.
2. **instagram-agent-skill** — ORA come lettura/adattamento (solo /ig-caption, /ig-reel, caroselli; no /ig-viral). MIT, nessuna API key — [GitHub](https://github.com/Jakeschincariol/instagram-agent-skill). Rischio: scorer quasi casuale, inglese.
3. **marketingskills (social, ad-creative, image, video)** — ORA come lettura selettiva. MIT, push 2026-11-11 — [GitHub](https://github.com/coreyhaines31/marketingskills); [API](https://api.github.com/repos/coreyhaines31/marketingskills)
4. **rembg** — ORA (solo per nuove foto con sfondo), modello birefnet/isnet, non bria-rmbg — [GitHub](https://github.com/danielgatis/rembg)
5. **Remotion + remotion-dev/skills** — DOPO (pilota di 1 Reel). Il piu' potente per Reel animati, skill ufficiali con captions; gratis fino a 3 persone; stack Node separato — [GitHub](https://github.com/remotion-dev/remotion); [pricing](https://www.remotion.dev/docs/license/pricing.md); [skills](https://github.com/remotion-dev/skills)
6. **faster-whisper** — DOPO, solo se si introduce voce fuori campo; MIT, word timestamps, CPU int8 — [GitHub](https://github.com/SYSTRAN/faster-whisper)
7. **Real-ESRGAN (ncnn-vulkan)** — DOPO e con cautela (prima provare foto originali Shopify); BSD-3, fermo al 2022 — [GitHub](https://github.com/xinntao/Real-ESRGAN)
8. **Satori** — NON ORA (Node, CSS ridotto; Playwright copre lo stesso caso da Python); attivo, release 9/10/2026 — [GitHub](https://github.com/vercel/satori); [releases](https://github.com/vercel/satori/releases)
9. **Revideo** — NON ORA (MIT, ma attivita' non verificabile; alternativa a Remotion solo se la licenza Remotion diventasse un problema) — [GitHub](https://github.com/redotvideo/revideo)
10. **MoviePy** — NON ADOTTARE (nessun guadagno su ffmpeg diretto, v2 rompe compatibilita') — [GitHub](https://github.com/Zulko/moviepy)
- Esclusi: Motion Canvas (nessuna release stabile dopo 12/2024) — [releases](https://github.com/motion-canvas/motion-canvas/releases); Polotno (non gratuito per uso commerciale) — [license](https://polotno.com/license); Templated (SaaS) — [templated.io](https://templated.io/alternative-to/bannerbear/); auto-subtitle (poco mantenuto) — [GitHub](https://github.com/m1guelpf/auto-subtitle); html-to-image (solo browser) — [GitHub](https://github.com/bubkoo/html-to-image); skill Composio di automazione Instagram (accesso diretto agli account, doppione di Metricool) — [awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)

### Inferences
- Il collo di bottiglia attuale non e' il motore di render ma la qualita' delle foto (470x980) e la ricchezza tipografica: per questo la priorita' e' (a) riscaricare foto a piena risoluzione, (b) layout HTML via Playwright, (c) eventualmente Remotion per Reel animati.
- Qualsiasi strumento con IA generativa sulle foto prodotto (upscaling, scontorno) va controllato a occhio per non alterare sigle e omologazioni, coerente con la regola "mai dati inventati" del runbook.
- Nessuno strumento tocca la regola del repo pubblico, purche' i modelli (pesi) non vengano committati nel repo (dimensioni) — inferenza.

### Gaps
- Nessuna prova pratica eseguita (per scelta: solo ricerca, nessuna installazione).
- Stato della licenza Remotion per il numero reale di persone dell'azienda: da confermare con il titolare.
