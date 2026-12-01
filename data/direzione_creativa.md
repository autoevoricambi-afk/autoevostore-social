# Direzione creativa AUTO EVO STORE

STATO: APPROVATA da Ivan il 1/12/2026 (messaggio in chat: "fai tutto, prendi le cose migliori e configurami tutto al 100%").
MODALITA_PUBBLICAZIONE: programma
(valori ammessi: `programma` = l'incarico settimanale programma direttamente su Metricool; `bozza` = carica come bozza e aspetta l'ok di Ivan nell'app; `report` = solo report, nessuna modifica a Metricool. Ivan può cambiare questa riga quando vuole.)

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

## Materiali che servono da Ivan (migliorano subito la qualità)
- Foto ad alta risoluzione fronte/retro dei flaconi più venduti (le attuali sono circa 470x980 px).
- 4-5 clip verticali di 3-5 s: mano sullo scaffale, dito sulla sigla, pacco con etichetta BRT (senza dati clienti).
- Una pagina del libretto con la tabella dell'olio, senza dati personali.
