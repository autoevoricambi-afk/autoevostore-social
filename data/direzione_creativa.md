# Direzione creativa AUTO EVO STORE

STATO: APPROVATA da Ivan il 1/12/2026 (messaggio in chat: "fai tutto, prendi le cose migliori e configurami tutto al 100%"; confermata con "porta a termine il piano ora").
MODALITA_PUBBLICAZIONE: bozza
(messa su "bozza" il 1/12 sera dopo la revisione di Ivan: nessuna programmazione senza la sua approvazione. Valori ammessi: `programma` = l'incarico settimanale programma direttamente su Metricool; `bozza` = carica come bozza e aspetta l'ok di Ivan nell'app; `report` = solo report, nessuna modifica a Metricool. Ivan può cambiare questa riga quando vuole.)

## Perché (dati Metricool 6/10-1/12/2026)
- Circa 88% degli spettatori dei Reel IG scorre via entro 3 secondi; tempo medio di visione 1-5,5 s; 0 salvataggi e 0 condivisioni su 22 Reel e 31 post.
- Il vecchio formato (fondo scuro, 5 scene uguali, 13 s, sigle piccole) era identico in ogni Reel e illeggibile da telefono.
- Il Reel migliore (126 visualizzazioni) usava foto reali da più lati: il prodotto vero funziona.

## Stile (generatore: tools/gen_v2.py, che riusa gli helper di tools/proto_dic.py)
- Fondo chiaro "officina" con griglia leggera, testo nero grande (Poppins Bold), evidenziatore giallo #FFD640 sulla parola chiave, accento ciano del logo, flaconi reali da products/*.png.
- Logo AUTO EVO STORE su ogni grafica; handle @autoevostore su ogni slide dei caroselli.
- Zone sicure: Reel e storie con testo tra y=230/250 e y=1440/1600 e destra libera da x=850; caroselli 1080x1350 con margine 80.
- La frase d'apertura è leggibile al fotogramma 0 e il movimento parte subito. Al massimo 6 parole per riga a schermo. Una sola idea per contenuto.

## Formati approvati
1. Reel prodotto (`reel_prodotto`): domanda di apertura, le sigle in scheda (max 4) una alla volta, avviso "decide il libretto", invito a mandare la targa in DM + BRT/reso. Circa 12 s.
2. Reel didattico (`reel_5w30`, `reel_c2c3` come modelli): un concetto con fonte ufficiale citata a schermo (SAE J300, ACEA).
3. Carosello da salvare (`CAROSELLI`): copertina, 4 passi numerati, slide riepilogo "In breve", slide finale con l'invito all'azione. 7 slide.
4. Storie: 12:30 anteprima del contenuto della sera; 19:00 domanda ("rispondi a questa storia") o servizio (BRT, reso, Europa, assistenza).

## Ritmo
- Feed 18:30 (sabato 12:00), IG e FB separati (FB con link diretto alla scheda o alla pagina guida, con UTM `autoevo_dic_2026_v2` o del mese).
- Alternanza settimanale: 2-3 Reel prodotto, 1-2 Reel didattici, 1-2 caroselli, 1 contenuto di fiducia (come lavoriamo, spedizione, reso).
- I giorni con il feed della campagna kit tagliando restano alla campagna: lì solo storie di servizio o domanda.

## Regole fisse (oltre a CLAUDE.md)
- Sigle e caratteristiche SOLO da titolo/tag Shopify o da fonte ufficiale citata. Mai compatibilità dalla sola viscosità.
- Prodotto ACTIVE con scorta > 0 verificato su Shopify il giorno della produzione. Selenia 0W-20 vietati.
- Non ripetere lo stesso prodotto entro 4 settimane nei Reel (deroga del titolare), entro 8 settimane negli altri formati. Evitare lo stesso olio presente in un kit della settimana.
- Caption IG: prima riga = apertura, poi sigle, avviso, DM, servizio, "autoevostore.it (link in bio)", massimo 5 hashtag.

## Misura (ogni domenica)
- Reel IG: % che scorre via entro 3 s (IGRE30), % oltre 3 s (IGRE28), tempo medio (IGRE24), salvataggi (IGRE12), condivisioni (IGRE21). Feed: copertura, salvataggi. FB Reel: visualizzazioni (FBRE10).
- Obiettivo del primo mese: scorrimento entro 3 s sotto l'80%, primi salvataggi e condivisioni. Cambiare una sola variabile alla volta.

## Aggiornamento 1/12/2026 dalla ricerca (reports/Design e marketing social lubrificanti.md)
Stato account (Metricool, 30/11/2026): Instagram 9 follower, Facebook 18. I benchmark del report riguardano account molto più grandi: ogni punto qui sotto è un'ipotesi da provare una alla volta, non una regola dimostrata. Prima di un nuovo calendario servono i 3 prototipi approvati da Ivan (Reel prodotto, carosello tecnico, contenuto di fiducia). Correzioni dettagliate in testa al report.
- Caroselli: da provare (per esempio 2 a settimana per 4 settimane) e confrontare con i Reel su salvataggi, richieste e ordini; i benchmark giustificano il test, non garantiscono il risultato. La slide 2 è una seconda apertura. Se dall'app si può, aggiungere musica al carosello.
- Serie fisse con nome, a rotazione: "Leggi l'etichetta", "Stessa gradazione, olio diverso", "Mito o verità?", "Domanda dai DM", "Come arriva il tuo olio" (quest'ultima solo con foto/clip reali di Ivan).
- Una sola richiesta, diversa per formato: carosello = "Salva per il prossimo tagliando"; Reel didattico = "Mandalo a chi deve fare il tagliando"; Reel prodotto e storie = "targa e modello in DM (o foto del libretto)". In didascalia una domanda aperta, mai chiedere like.
- Hashtag: 3 mirati (non 5); parole chiave dentro la didascalia.
- Zone sicure dei Reel: frase d'apertura, sigle e richiesta entro y=1300; sotto (fino a 1420) solo righe secondarie (fonte, BRT/reso). Margine sinistro almeno 65 px, destra libera da x=850.
- Fotogramma 0: frase d'apertura + flacone vero insieme. Logo piccolo presente per tutto il video (già in gen_v2).
- Appena arrivano le clip di Ivan: almeno una clip vera (mano, scaffale, pacco BRT) in ogni Reel.
- Facebook: il link diretto alla scheda (con UTM) resta nel testo. Un eventuale test con il link nel primo commento si giudica su clic UTM, richieste e ordini, non sulle reazioni.
- Calendario stagionale: cambio olio prima dell'inverno (ora) e a fine inverno; controllo prima delle vacanze in primavera/estate.
- Commenti critici: risposta pubblica entro 24 ore lavorative. Recensioni: solo vere, con consenso, anonime, senza scartare le negative.
- Strumenti: nessuna nuova installazione obbligatoria. Da provare quando serve: rembg con modello birefnet o isnet (non il predefinito, che per uso commerciale è a pagamento) per nuove foto con sfondo. Prima di ingrandire le foto, cercare su Shopify gli originali a risoluzione più alta.

## Misura in più (ogni domenica, oltre a quella sopra)
- Per ogni contenuto: condivisioni registrate (IGRE21) e copertura con i numeri assoluti, salvataggi, clic UTM; richieste pertinenti (DM/eBay/email con targa o modello) e quanti diventano ordini, con il margine (li annota Ivan); lettura a 72 ore e a 7 giorni.

## Materiali che servono da Ivan (migliorano subito la qualità)
- Foto ad alta risoluzione fronte/retro dei flaconi più venduti (le attuali sono circa 470x980 px).
- 4-5 clip verticali di 3-5 s: mano sullo scaffale, dito sulla sigla, pacco con etichetta BRT (senza dati clienti).
- Una pagina del libretto con la tabella dell'olio, senza dati personali.
