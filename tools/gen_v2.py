"""AUTO EVO STORE — contenuti nuovo stile (direzione approvata da Ivan il 1/12/2026).
Fondo chiaro "officina", testo nero grande, evidenziatore giallo, accento ciano, flaconi reali.
Zone sicure (regole adattate da instagram-agent-skill, MIT, Jake Schincariol):
  Reel 1080x1920: testo tra y=230 e y=1440, destra libera da x=850; frase d'apertura leggibile al fotogramma 0.
  Storie 1080x1920: testo tra y=250 e y=1600. Caroselli 1080x1350: margine 80, numerazione, handle su ogni slide.
Fatti tecnici SOLO da titolo/tag Shopify o da fonte ufficiale citata (SAE J300, ACEA).
Uso: python3 tools/gen_v2.py            -> genera tutto in media/2026-12-v2/ + data/piano_v2_dic.json"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from proto_dic import (font, canvas, bottle, shadow_paste, text, marker, pill, encode, prog,
                       LOGO, BRT, INK, GREY, YEL, CY, WHITE, FPS)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + '/media/2026-12-v2'
RAW = 'https://raw.githubusercontent.com/autoevoricambi-afk/autoevostore-social/main/media/2026-12-v2/'
SITE = 'https://www.autoevostore.it'
W, H = 1080, 1920
TX = 80          # margine sinistro testo
HANDLE = '@autoevostore'


def logo(im, x, y, w=210):
    lg = LOGO.crop(LOGO.getbbox()); lg = lg.resize((w, int(lg.height * w / lg.width)))
    im.alpha_composite(lg, (int(x), int(y)))


def brt_line(im, y, l1='Spedizione gratuita in Italia 24/48 h', l2='Reso entro 14 giorni'):
    d = ImageDraw.Draw(im)
    br = BRT.resize((130, int(BRT.height * 130 / BRT.width)))
    im.alpha_composite(br, (TX, y))
    text(d, (TX + 160, y - 4), l1, 40, w='Medium')
    text(d, (TX + 160, y + 46), l2, 40, fill=GREY, w='Medium')


# ------------------------------------------------------------------ REEL PRODOTTO
def reel_prodotto(c):
    """c: hook (righe), mark (indice riga evidenziata), foto, name, specs (<=4), warn (righe), warn_mark"""
    def fr(t):
        im = canvas(W, H); d = ImageDraw.Draw(im)
        logo(im, TX, 250)
        if t < 3.0:
            y = 380
            hs = min([92] + [int(92 * 760 / d.textlength(l, font=font(92))) for l in c['hook'] if d.textlength(l, font=font(92)) > 760])
            for i, line in enumerate(c['hook']):
                if i == c.get('mark', -1):
                    marker(im, (TX, y), line, hs, k=prog(t, 0.1, 0.6))
                else:
                    text(d, (TX, y), line, hs)
                y += int(hs * 1.2)
            B = bottle(c['foto'], 820)
            by = 1880 - B.height + (1 - prog(t, 0.0, 0.8)) * 600
            shadow_paste(im, B, W * 0.62 - B.width / 2, by)
        elif t < 7.6:
            b2 = bottle(c['foto'], 760)
            shadow_paste(im, b2, W * 0.70 - b2.width / 2, 1820 - b2.height)
            text(d, (TX, 380), 'In scheda', 52, fill=GREY, w='Medium')
            text(d, (TX, 445), c['name'][0], 64)
            if len(c['name']) > 1:
                text(d, (TX, 520), c['name'][1], 64)
            n = len(c['specs']); step = (7.0 - 3.4) / n
            for i, s in enumerate(c['specs']):
                a = 3.4 + i * step
                if t > a:
                    act = int((t - 3.4) // step) == i
                    pill(im, TX, 640 + i * 150, s, 58, k=prog(t, a, a + 0.3), bg=YEL if act else WHITE)
        elif t < 9.8:
            text(d, (TX, 380), 'Attenzione', 64, fill=CY)
            y = 470
            for line in c['warn']:
                text(d, (TX, y), line, 84); y += 100
            y += 40
            marker(im, (TX, y), c['warn_mark'][0], 70, k=prog(t, 8.2, 8.8))
            if len(c['warn_mark']) > 1:
                text(d, (TX, y + 95), c['warn_mark'][1], 70)
            b3 = bottle(c['foto'], 480)
            shadow_paste(im, b3, W * 0.70 - b3.width / 2, 1820 - b3.height, alpha=0.9)
        else:
            text(d, (TX, 420), 'Mandaci la targa', 92)
            text(d, (TX, 530), 'in DM.', 92)
            marker(im, (TX, 680), 'Controlliamo noi la sigla.', 62, k=prog(t, 10.0, 10.6))
            b4 = bottle(c['foto'], 470)
            shadow_paste(im, b4, W * 0.70 - b4.width / 2, 790)
            brt_line(im, 1310)
        return im
    return fr, 12.2


# ------------------------------------------------------------------ REEL DIDATTICO 5W-30
def reel_5w30():
    big = font(250)
    parts = ['5', 'W', '-', '30']

    def fr(t):
        im = canvas(W, H); d = ImageDraw.Draw(im)
        logo(im, TX, 250)
        widths = [d.textlength(p, font=big) for p in parts]
        x0 = (W - sum(widths)) / 2; y = 470
        if t < 7.6:
            hl = (0, 1) if 1.6 <= t < 4.6 else ((3,) if 4.6 <= t else None)
            x = x0
            for i, p in enumerate(parts):
                col = INK if (hl is None or i in hl) else (200, 196, 188)
                if hl and i in hl:
                    st = 1.6 if hl == (0, 1) else 4.6
                    k = prog(t, st, st + 0.35)
                    d.rounded_rectangle([x - 6, y + 60, x - 6 + (widths[i] + 12) * k, y + 280], radius=14, fill=YEL)
                d.text((x, y), p, font=big, fill=col); x += widths[i]
            if t < 1.6:
                text(d, (W / 2, 380), 'Lo leggi su ogni flacone.', 54, fill=GREY, w='Medium', anchor='ma')
                text(d, (W / 2, 860), 'Sai cosa vuol dire?', 80, anchor='ma')
            elif t < 4.6:
                text(d, (W / 2, 860), 'W = Winter (inverno)', 72, anchor='ma')
                text(d, (W / 2, 960), 'Il numero con la W indica', 52, w='Medium', anchor='ma')
                text(d, (W / 2, 1025), "come scorre l'olio a freddo.", 52, w='Medium', anchor='ma')
                marker(im, (W / 2, 1130), 'Più basso = più fluido', 62, k=prog(t, 2.6, 3.2), anchor='ma')
            else:
                text(d, (W / 2, 860), 'Il secondo numero', 72, anchor='ma')
                text(d, (W / 2, 960), 'indica la viscosità a', 52, w='Medium', anchor='ma')
                text(d, (W / 2, 1025), 'temperatura di esercizio', 52, w='Medium', anchor='ma')
                marker(im, (W / 2, 1130), '(100 °C)', 62, k=prog(t, 5.5, 6.0), anchor='ma')
            text(d, (W / 2, 1360), 'Fonte: classificazione SAE J300', 34, w='Regular', fill=GREY, anchor='ma')
        elif t < 11.0:
            text(d, (TX, 380), 'Ma 5W-30', 92)
            x = marker(im, (TX, 490), 'da solo', 92, k=prog(t, 7.7, 8.2))
            text(d, (x + 26, 490), 'non basta.', 92)
            a = bottle('castrol_edge_ll3_5w30', 560); b = bottle('petronas_xs_5w30', 560)
            ka = prog(t, 7.8, 8.4); kb = prog(t, 8.4, 9.0)
            shadow_paste(im, a, 150, 660 + (1 - ka) * 300, alpha=max(ka, 0.01))
            shadow_paste(im, b, 560, 660 + (1 - kb) * 300, alpha=max(kb, 0.01))
            if t > 9.2:
                pill(im, 90, 1280, 'VW 504.00 / 507.00', 38, k=prog(t, 9.2, 9.5))
                pill(im, 560, 1280, 'GM dexos2', 38, k=prog(t, 9.6, 9.9))
        else:
            text(d, (TX, 420), 'Sul libretto cerca', 84)
            marker(im, (TX, 540), 'la sigla del costruttore.', 66, k=prog(t, 11.1, 11.6))
            text(d, (TX, 740), 'Non la trovi?', 70, fill=CY)
            text(d, (TX, 840), 'Mandaci la targa in DM.', 70)
            text(d, (TX, 940), 'La cerchiamo noi.', 70)
            text(d, (TX, 1300), 'Salva il Reel per il prossimo tagliando', 42, w='Medium', fill=GREY)
        return im
    return fr, 13.5


# ------------------------------------------------------------------ REEL DIDATTICO ACEA C2 / C3
def reel_c2c3():
    def fr(t):
        im = canvas(W, H); d = ImageDraw.Draw(im)
        logo(im, TX, 250)
        if t < 2.6:
            text(d, (TX, 380), 'Sul flacone:', 56, fill=GREY, w='Medium')
            marker(im, (TX, 470), 'C2', 230, k=prog(t, 0.1, 0.5))
            text(d, (TX + 430, 560), 'o', 120, fill=GREY)
            text(d, (TX + 560, 470), 'C3', 230)
            text(d, (TX, 800), 'Che differenza fa?', 84)
            a = bottle('selenia_digitek_0w30', 520); b = bottle('castrol_edge_ll3_5w30', 520)
            shadow_paste(im, a, 150, 1000 + (1 - prog(t, 0, 0.7)) * 500)
            shadow_paste(im, b, 560, 1000 + (1 - prog(t, 0.2, 0.9)) * 500)
        elif t < 6.2:
            text(d, (TX, 380), 'Due categorie ACEA', 80)
            text(d, (TX, 480), 'diverse.', 80)
            a = bottle('selenia_digitek_0w30', 600); b = bottle('castrol_edge_ll3_5w30', 600)
            shadow_paste(im, a, 130, 640); shadow_paste(im, b, 560, 640)
            if t > 3.2:
                pill(im, 110, 1290, 'ACEA C2', 50, k=prog(t, 3.2, 3.5), bg=YEL)
            if t > 3.9:
                pill(im, 560, 1290, 'ACEA C3', 50, k=prog(t, 3.9, 4.2), bg=YEL)
            if t > 4.6:
                text(d, (TX, 1420), 'Selenia Digitek 0W-30 · Castrol EDGE LL III 5W-30', 32, fill=GREY, w='Medium')
        elif t < 9.4:
            text(d, (TX, 380), 'La lettera C', 92)
            text(d, (TX, 500), 'indica oli per motori', 60, w='Medium')
            text(d, (TX, 575), 'con sistemi di', 60, w='Medium')
            marker(im, (TX, 660), 'post-trattamento', 72, k=prog(t, 6.6, 7.2))
            text(d, (TX, 770), 'dei gas di scarico.', 60, w='Medium')
            text(d, (TX, 920), 'C2 e C3 non sono', 72)
            text(d, (TX, 1015), 'la stessa cosa.', 72)
            text(d, (TX, 1360), 'Fonte: ACEA European Oil Sequences', 34, w='Regular', fill=GREY)
        else:
            text(d, (TX, 420), 'Quale serve?', 92)
            marker(im, (TX, 540), 'Lo indica il libretto.', 72, k=prog(t, 9.6, 10.2))
            text(d, (TX, 740), 'Non sei sicuro?', 70, fill=CY)
            text(d, (TX, 840), 'Mandaci la targa in DM.', 70)
            brt_line(im, 1310)
        return im
    return fr, 12.4


# ------------------------------------------------------------------ STORIE
def story_teaser(kicker, hook, foto, label='Nuovo Reel sul profilo'):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    logo(im, TX, 270)
    text(d, (TX, 420), kicker, 54, fill=CY)
    y = 510
    for i, line in enumerate(hook):
        (marker(im, (TX, y), line, 90) if i == len(hook) - 1 else text(d, (TX, y), line, 90)); y += 110
    if foto:
        fotos = foto if isinstance(foto, list) else [foto]
        n = len(fotos); hb = 640 if n == 1 else 520
        for j, f in enumerate(fotos):
            b = bottle(f, hb)
            cx = W / 2 if n == 1 else (W * (0.30 + 0.40 * j / max(1, n - 1)))
            shadow_paste(im, b, cx - b.width / 2, 1560 - b.height)
    pill(im, TX, y + 20, label, 40, bg=YEL)
    return im


def story_ask(q, sub='Rispondi a questa storia: ti leggiamo noi.'):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    logo(im, TX, 270)
    text(d, (TX, 440), 'Domanda per te', 54, fill=CY)
    y = 530
    for line in q:
        text(d, (TX, y), line, 96); y += 115
    marker(im, (TX, y + 40), sub.split(':')[0] + ':', 56)
    text(d, (TX, y + 125), sub.split(':')[1].strip(), 56, w='Medium')
    d.rounded_rectangle([TX, 1330, W - TX, 1460], radius=24, outline=INK, width=4, fill=WHITE)
    text(d, (TX + 40, 1372), 'Scrivi qui la targa o il modello…', 44, fill=GREY, w='Medium')
    return im


SERV = {
    'brt': ('Spedizione', ['Gratis in Italia.', '24/48 ore.'], 'Con corriere BRT, fino a casa tua.'),
    'reso': ('Acquista sereno', ['Reso entro', '14 giorni.'], 'Condizioni su autoevostore.it'),
    'europa': ('Spediamo anche in Europa', ['3-7 giorni', 'lavorativi.'], 'Escluse Cipro e Malta.'),
    'assistenza': ('Assistenza vera', ['Lun-ven', '9:00-18:00.'], 'Scrivici targa, modello e anno: verifichiamo noi la specifica.'),
}


def story_service(kind, foto=None):
    kick, lines, sub = SERV[kind]
    im = canvas(W, H); d = ImageDraw.Draw(im)
    logo(im, TX, 270)
    text(d, (TX, 440), kick, 56, fill=CY)
    y = 530
    for i, line in enumerate(lines):
        (marker(im, (TX, y), line, 120) if i == 1 else text(d, (TX, y), line, 120)); y += 140
    words = sub.split(' '); row = ''; yy = y + 30
    for wd in words:
        if d.textlength(row + ' ' + wd, font=font(48, 'Medium')) > 880:
            text(d, (TX, yy), row.strip(), 48, w='Medium'); yy += 64; row = ''
        row += ' ' + wd
    text(d, (TX, yy), row.strip(), 48, w='Medium')
    if kind == 'brt':
        br = BRT.resize((260, int(BRT.height * 260 / BRT.width))); im.alpha_composite(br, (TX, yy + 110))
    if foto:
        b = bottle(foto, 520); shadow_paste(im, b, W - b.width - 120, 1560 - b.height)
    return im


# ------------------------------------------------------------------ CAROSELLI 1080x1350
CW, CH = 1080, 1350


def cslide(s, i, n):
    im = canvas(CW, CH); d = ImageDraw.Draw(im)
    logo(im, TX, 60, 180)
    text(d, (CW - TX, 78), f'{i + 1}/{n}', 36, fill=GREY, w='Medium', anchor='ra')
    text(d, (TX, CH - 90), HANDLE, 32, fill=GREY, w='Medium')
    k = s['k']
    if k == 'cover':
        y = 250
        for j, line in enumerate(s['title']):
            (marker(im, (TX, y), line, 104) if j == s.get('mark', -1) else text(d, (TX, y), line, 104)); y += 125
        text(d, (TX, y + 10), s['sub'], 52, w='Medium')
        fotos = s.get('fotos', [])
        for j, f in enumerate(fotos):
            b = bottle(f, 430); cx = CW * (0.25 + 0.25 * j) if len(fotos) == 3 else CW / 2
            shadow_paste(im, b, cx - b.width / 2, 1180 - b.height)
        pill(im, CW - TX - 330, CH - 125, 'Salva il post', 36, bg=YEL)
    elif k == 'step':
        d.ellipse([TX, 190, TX + 110, 300], fill=INK); text(d, (TX + 55, 245), str(s['num']), 64, fill=YEL, anchor='mm')
        y = 350
        for line in s['title']:
            text(d, (TX, y), line, 84); y += 100
        y += 30
        for line in s.get('body', []):
            text(d, (TX, y), line, 46, w='Medium'); y += 62
        y += 20
        for j, p in enumerate(s.get('pills', [])):
            pill(im, TX, y, p, 46, bg=YEL if j == 0 else WHITE); y += 115
        if s.get('big'):
            marker(im, (TX, y), s['big'], 150); y += 200
        if s.get('foto'):
            b = bottle(s['foto'], 520); shadow_paste(im, b, CW - b.width - 90, 1180 - b.height)
        if s.get('foot'):
            text(d, (TX, 1170), s['foot'], 44, fill=CY)
    elif k == 'recap':
        text(d, (TX, 200), s['title'], 84)
        y = 340
        for j, it in enumerate(s['items']):
            d.ellipse([TX, y, TX + 70, y + 70], fill=INK); text(d, (TX + 35, y + 35), str(j + 1), 40, fill=YEL, anchor='mm')
            text(d, (TX + 100, y + 6), it, 46, w='Medium'); y += 120
        text(d, (TX, y + 30), 'Fai uno screenshot o salva il post.', 44, fill=CY)
    else:  # cta
        y = 260
        for line in s['title']:
            text(d, (TX, y), line, 104); y += 125
        marker(im, (TX, y + 30), s['mark'], 66); y += 150
        for line in s.get('body', []):
            text(d, (TX, y), line, 46, w='Medium'); y += 62
        brt_line(im, 1010)
        text(d, (TX, 1170), 'autoevostore.it (link in bio)', 44, fill=CY)
    return im


CAROSELLI = {
 'quattro_dati': [
   {'k': 'cover', 'title': ['Prima di', 'ordinare', "l'olio"], 'mark': 1, 'sub': '4 dati da avere sotto mano',
    'fotos': ['castrol_edge_ll3_5w30', 'mobil1_esp_5w30', 'petronas_xs_5w30']},
   {'k': 'step', 'num': 1, 'title': ['Modello, anno', 'e motorizzazione'], 'body': ['Esempio:'], 'pills': ['Golf VII · 2016 · 1.6 TDI 105 CV'],
    'foot': 'Motori diversi, olio diverso.'},
   {'k': 'step', 'num': 2, 'title': ['La viscosità'], 'big': '5W-30', 'body': ['Sul libretto di uso e manutenzione,', 'alla voce olio motore.'],
    'foot': 'Da sola non basta: guarda il dato 3.'},
   {'k': 'step', 'num': 3, 'title': ['La specifica', 'del costruttore'], 'pills': ['VW 504.00 / 507.00', 'GM dexos2', 'FIAT 9.55535-…'],
    'foto': 'castrol_edge_ll3_5w30', 'foot': 'È la sigla che decide.'},
   {'k': 'step', 'num': 4, 'title': ['Quanto olio', 'serve'], 'body': ['Sul libretto cerca la capacità', 'con sostituzione del filtro.', '', 'Così ordini i litri giusti.']},
   {'k': 'recap', 'title': 'In breve', 'items': ['Modello, anno e motore', 'Viscosità (es. 5W-30)', 'Specifica del costruttore', 'Quantità con filtro']},
   {'k': 'cta', 'title': ['Non trovi', 'un dato?'], 'mark': 'Mandaci la targa in DM.', 'body': ['Lo cerchiamo noi e ti indichiamo', 'la specifica giusta.']},
 ],
 'etichetta_xs': [
   {'k': 'cover', 'title': ["Leggi l'etichetta", 'in 4 punti'], 'mark': 1, 'sub': 'Esempio reale, flacone da 1 L',
    'fotos': ['petronas_xs_5w30']},
   {'k': 'step', 'num': 1, 'title': ['Marca e linea'], 'pills': ['Syntium Prime XS'], 'foto': 'petronas_xs_5w30',
    'body': ['Il nome completo identifica', 'il prodotto esatto.']},
   {'k': 'step', 'num': 2, 'title': ['La gradazione'], 'big': '5W-30', 'body': ['Classificazione SAE J300:', 'freddo (5W) e caldo (30).']},
   {'k': 'step', 'num': 3, 'title': ['La categoria ACEA'], 'pills': ['ACEA C3'], 'foto': 'petronas_xs_5w30',
    'body': ['La lettera C indica oli per motori', 'con post-trattamento dei gas', 'di scarico (fonte: ACEA).']},
   {'k': 'step', 'num': 4, 'title': ["L'approvazione", 'del costruttore'], 'pills': ['GM dexos2', 'GM dexos D'], 'foto': 'petronas_xs_5w30',
    'foot': 'Deve coincidere con il libretto.'},
   {'k': 'recap', 'title': 'In breve', 'items': ['Marca e linea', 'Gradazione SAE', 'Categoria ACEA', 'Approvazione del costruttore']},
   {'k': 'cta', 'title': ['Hai un flacone', 'davanti?'], 'mark': 'Mandaci foto e targa in DM.', 'body': ['Ti diciamo se la sigla è quella', 'richiesta dalla tua auto.']},
 ],
 'come_lavoriamo': [
   {'k': 'cover', 'title': ['Dal tuo', 'messaggio', 'alla consegna'], 'mark': 1, 'sub': 'Come lavora AUTO EVO STORE',
    'fotos': ['mannol_longlife_504_507', 'total_ineo_mc3', 'selenia_wr_5w40_diesel']},
   {'k': 'step', 'num': 1, 'title': ['Ci scrivi'], 'body': ['In DM: targa, oppure modello,', 'anno e motorizzazione.']},
   {'k': 'step', 'num': 2, 'title': ['Verifichiamo', 'la specifica'], 'body': ['Controlliamo la sigla richiesta', 'dal costruttore e ti mandiamo', 'il prodotto giusto.']},
   {'k': 'step', 'num': 3, 'title': ['Spediamo', 'con BRT'], 'pills': ['Gratis in Italia · 24/48 ore'], 'body': ['Europa: 3-7 giorni lavorativi', '(escluse Cipro e Malta).']},
   {'k': 'step', 'num': 4, 'title': ['Sei coperto'], 'pills': ['Reso entro 14 giorni'], 'body': ['Assistenza lun-ven 9:00-18:00.']},
   {'k': 'recap', 'title': 'In breve', 'items': ['Ci scrivi in DM', 'Verifichiamo la specifica', 'Spedizione BRT gratuita', 'Reso entro 14 giorni']},
   {'k': 'cta', 'title': ['Hai un', 'tagliando', 'in arrivo?'], 'mark': 'Scrivici ora in DM.', 'body': []},
 ],
}

# ------------------------------------------------------------------ PIANO 9-20/12
UTM = '?utm_source=facebook&utm_medium=organic_social&utm_campaign=autoevo_dic_2026_v2&utm_content=ae-{d}-{h}-{t}'
P_ESP = dict(hook=['BMW, Mercedes', 'e Volkswagen', 'sulla stessa', 'etichetta?'], mark=2, foto='mobil1_esp_5w30',
             name=['Mobil 1 ESP 5W-30', 'flacone 1 L'], specs=['ACEA C3', 'BMW LL-04', 'MB 229.52', 'VW 504.00 / 507.00'],
             warn=['Non vale per', 'ogni BMW,', 'Mercedes o VW.'], warn_mark=['Decide la sigla', 'sul tuo libretto.'],
             handle='mobil-1-esp-5w-30-acea-c3-bmw-ll-04-mb-229-52-vw-504-507-psa-rn0710-c30')
P_ATF = dict(hook=['Cambio automatico', 'e servosterzo:', 'stesso olio?'], mark=2, foto='mannol_atf_dexron3',
             name=['Mannol Automatic Plus', 'ATF Dexron III · 1 L'], specs=['GM Dexron III', 'MB 236.1', 'TO-2', 'Servosterzo'],
             warn=['Non tutti i cambi', 'automatici usano', 'Dexron III.'], warn_mark=['Decide il libretto', 'della tua auto.'],
             handle='mannol-automatic-plus-atf-dexron-iii-olio-cambio-automatico-e-servosterzo-to-2')
P_DIESEL = dict(hook=['Diesel FIAT?', 'Cerca N2', 'o N3.'], mark=1, foto='selenia_wr_5w40_diesel',
                name=['Selenia WR Diesel', '5W-40 · 1 L'], specs=['ACEA A3/B4', 'API SN / CF', 'FIAT 9.55535-N2', 'FIAT 9.55535-N3'],
                warn=['Non ogni diesel', 'FIAT chiede', 'N2 o N3.'], warn_mark=['La sigla giusta', 'è sul libretto.'],
                handle='selenia-wr-5w40-diesel-fiat-955535-n2-n3-api-sn-acea-a3-b4')
P_0W20 = dict(hook=['0W-20', 'sul libretto?', 'Leggi la sigla.'], mark=2, foto='castrol_edge_0w20_c5',
              name=['Castrol EDGE 0W-20 C5', 'flacone 1 L'], specs=['ACEA C5 / C6', 'GM dexos1 Gen 3', 'MB 229.71', 'Ford WSS-M2C947-B1'],
              warn=['La gradazione', 'da sola non', 'basta.'], warn_mark=['Conta la sigla', 'del costruttore.'],
              handle='castrol-edge-0w-20-c5-olio-motore-acea-c5-c6-dexos1-gen-3-mb-229-71')

FOOT_IG = "\n\nSpedizione gratuita in Italia 24/48 ore con BRT · reso entro 14 giorni.\n\nautoevostore.it (link in bio)\n\n"


def cap_prod(p, first):
    n1 = p['name'][1].split('·')[0].strip()
    full = (p['name'][0] + ('' if n1.startswith('flacone') else ' ' + n1)) + ' (flacone 1 L)'
    return (f"{first}\n\n{full} riporta in scheda: {' · '.join(p['specs'])}.\n\n"
            f"{' '.join(p['warn'])} {' '.join(p['warn_mark'])}\n\n"
            "Mandaci la targa in DM: controlliamo noi la sigla giusta.")


PLAN = [
 # (data, ora, tipo, chiave, ig_type, contenuto)
 dict(d='2026-12-09', h='18:30', kind='reel', key='d_5w30', fb='/pages/link', tags='#autoevostore #oliomotore #5w30 #tagliando #manutenzioneauto',
      alt='Reel didattico: cosa vuol dire 5W-30. W sta per winter, il primo numero indica il comportamento a freddo, il secondo la viscosità a 100 °C (SAE J300). Due flaconi 5W-30 con sigle diverse.',
      text="5W-30: sai cosa vuol dire?\n\n• La W sta per winter (inverno): il numero prima della W indica come scorre l'olio a freddo. Più è basso, più è fluido a freddo.\n• Il numero dopo indica la viscosità a temperatura di esercizio (100 °C).\n(Classificazione SAE J300)\n\nMa due oli 5W-30 possono avere sigle diverse: per esempio VW 504.00/507.00 oppure GM dexos2. Quella giusta la decide il libretto della tua auto.\n\nNon la trovi? Mandaci la targa in DM: la cerchiamo noi.\nSalva il Reel per il prossimo tagliando.",
      s1=('teaser', 'Stasera alle 18:30', ['5W-30.', 'Sai cosa', 'vuol dire?'], ['castrol_edge_ll3_5w30', 'petronas_xs_5w30']),
      s2=('ask', ['Che gradazione', 'chiede la', 'tua auto?'])),
 dict(d='2026-12-10', h=None, s1=('service', 'brt', 'mobil1_esp_5w30'), s2=('ask', ['Sai dove trovi', 'la specifica', 'sul libretto?'])),
 dict(d='2026-12-11', h='18:30', kind='carousel', key='quattro_dati', fb='/pages/link', tags='#autoevostore #oliomotore #tagliando #manutenzioneauto #faidate',
      text="Prima di ordinare l'olio, tieni sotto mano 4 dati:\n\n1. Modello, anno e motorizzazione\n2. La viscosità (es. 5W-30)\n3. La specifica del costruttore (es. VW 504.00/507.00, GM dexos2, FIAT 9.55535-…)\n4. La quantità con sostituzione del filtro\n\nI dati 2, 3 e 4 sono sul libretto di uso e manutenzione.\nNon trovi un dato? Mandaci la targa in DM: lo cerchiamo noi.\n\nSalva il post per il prossimo tagliando.",
      s1=('teaser', 'Stasera alle 18:30', ['Prima di', "ordinare l'olio:", '4 dati.'], ['castrol_edge_ll3_5w30', 'mobil1_esp_5w30'], 'Nuovo post sul profilo')),
 dict(d='2026-12-12', h=None, s1=('service', 'reso', 'total_ineo_mc3'), s2=('service', 'europa', None)),
 dict(d='2026-12-13', h='18:30', kind='reel', key='p_esp', prod=P_ESP, tags='#autoevostore #oliomotore #mobil1 #5w30 #tagliando',
      first='BMW, Mercedes e Volkswagen sulla stessa etichetta?',
      s1=('teaser', 'Stasera alle 18:30', ['Tre costruttori.', 'Un flacone.'], 'mobil1_esp_5w30')),
 dict(d='2026-12-14', h='18:30', kind='reel', key='p_atf', prod=P_ATF, tags='#autoevostore #atf #cambioautomatico #servosterzo #mannol',
      first='Cambio automatico e servosterzo: stesso olio?',
      s1=('teaser', 'Stasera alle 18:30', ['Cambio automatico', 'e servosterzo:', 'stesso olio?'], 'mannol_atf_dexron3'),
      s2=('ask', ['Sai che fluido', 'chiede il tuo', 'cambio?'])),
 dict(d='2026-12-15', h=None, s1=('service', 'assistenza', None), s2=('ask', ['Tagliando entro', 'Natale?', 'Scrivici ora.'], 'Rispondi a questa storia: ti aiutiamo noi.')),
 dict(d='2026-12-16', h='18:30', kind='carousel', key='etichetta_xs', fb='/pages/omologazioni', tags='#autoevostore #oliomotore #petronas #5w30 #dexos2',
      text="Leggi l'etichetta di un olio in 4 punti. Esempio reale: Petronas Syntium Prime XS 5W-30.\n\n1. Marca e linea: il nome completo identifica il prodotto esatto.\n2. Gradazione 5W-30 (classificazione SAE J300).\n3. Categoria ACEA C3: la lettera C indica oli per motori con sistemi di post-trattamento dei gas di scarico (fonte: ACEA).\n4. Approvazioni del costruttore: GM dexos2 · GM dexos D. Devono coincidere con il libretto.\n\nHai un flacone davanti e non sai se va bene? Mandaci foto e targa in DM.\n\nSalva il post.",
      s1=('teaser', 'Stasera alle 18:30', ["Leggi l'etichetta", 'in 4 punti.'], 'petronas_xs_5w30', 'Nuovo post sul profilo'),
      s2=('ask', ['Quale sigla', 'trovi sul', 'tuo flacone?'])),
 dict(d='2026-12-17', h='18:30', kind='reel', key='d_c2c3', fb='/pages/omologazioni', tags='#autoevostore #oliomotore #acea #tagliando #manutenzioneauto',
      alt='Reel didattico: ACEA C2 o C3. Due flaconi reali, Selenia Digitek 0W-30 (ACEA C2) e Castrol EDGE LongLife III 5W-30 (ACEA C3). La lettera C indica oli per motori con post-trattamento dei gas di scarico (ACEA).',
      text="ACEA C2 o C3?\n\nSono due categorie ACEA diverse. La lettera C indica oli per motori con sistemi di post-trattamento dei gas di scarico (fonte: ACEA European Oil Sequences).\n\nNel Reel:\n• Selenia Digitek Pure Energy 0W-30: ACEA C2 · FIAT 9.55535-GS1\n• Castrol EDGE LongLife III 5W-30: ACEA C3 · VW 504.00 / 507.00\n\nQuale serve alla tua auto lo indica il libretto. Non sei sicuro? Mandaci la targa in DM.",
      s1=('teaser', 'Stasera alle 18:30', ['C2 o C3?', 'Che differenza', 'fa?'], ['selenia_digitek_0w30', 'castrol_edge_ll3_5w30']),
      s2=('ask', ['C2 o C3:', 'quale chiede', 'la tua auto?'])),
 dict(d='2026-12-18', h='18:30', kind='reel', key='p_diesel', prod=P_DIESEL, tags='#autoevostore #oliomotore #selenia #diesel #fiat',
      first='Diesel FIAT? Cerca N2 o N3 in etichetta.',
      s1=('teaser', 'Stasera alle 18:30', ['Diesel FIAT?', 'Cerca N2 o N3.'], 'selenia_wr_5w40_diesel'),
      s2=('ask', ['Che diesel', 'guidi?'])),
 dict(d='2026-12-19', h='12:00', kind='reel', key='p_0w20', prod=P_0W20, tags='#autoevostore #oliomotore #castrol #0w20 #tagliando',
      first='0W-20 sul libretto? Leggi la sigla del costruttore.',
      s1=('teaser', 'Uscito alle 12:00', ['0W-20', 'sul libretto?'], 'castrol_edge_0w20_c5'),
      s2=('service', 'brt', 'castrol_edge_0w20_c5')),
 dict(d='2026-12-20', h='18:30', kind='carousel', key='come_lavoriamo', fb='/pages/link', tags='#autoevostore #oliomotore #tagliando #spedizionegratuita #brt',
      text="Come lavoriamo, dal tuo messaggio alla consegna:\n\n1. Ci scrivi in DM: targa, oppure modello, anno e motorizzazione.\n2. Verifichiamo la specifica richiesta dal costruttore.\n3. Spediamo con BRT: gratis in Italia in 24/48 ore. Europa 3-7 giorni lavorativi (escluse Cipro e Malta).\n4. Reso entro 14 giorni, assistenza lun-ven 9:00-18:00.\n\nHai un tagliando in arrivo? Scrivici ora in DM.",
      s1=('teaser', 'Stasera alle 18:30', ['Dal tuo messaggio', 'alla consegna.'], ['mannol_longlife_504_507', 'total_ineo_mc3', 'selenia_wr_5w40_diesel'], 'Nuovo post sul profilo'),
      s2=('ask', ['Hai una domanda', 'sul tuo', 'tagliando?'])),
]


def render_story(spec):
    k = spec[0]
    if k == 'teaser':
        im = story_teaser(spec[1], spec[2], spec[3], spec[4] if len(spec) > 4 else 'Nuovo Reel sul profilo')
        alt = f"Storia AUTO EVO STORE: {spec[1]}. {' '.join(spec[2])}"
    elif k == 'ask':
        im = story_ask(spec[1], spec[2]) if len(spec) > 2 else story_ask(spec[1])
        alt = f"Storia AUTO EVO STORE, domanda: {' '.join(spec[1])} Rispondi alla storia o scrivici targa e modello in DM."
    else:
        im = story_service(spec[1], spec[2])
        kick, lines, sub = SERV[spec[1]]
        alt = f"Storia AUTO EVO STORE: {kick}. {' '.join(lines)} {sub}"
    return im, alt


def build(PLAN=PLAN, out_json='piano_v2_dic.json'):
    os.makedirs(OUT, exist_ok=True)
    plan = []
    for e in PLAN:
        d, h = e['d'], e['h']
        item = {'date': d, 'hour': h, 'stories': []}
        for slot, hh in (('s1', '12:30'), ('s2', '19:00')):
            if slot in e:
                im, alt = render_story(e[slot])
                fn = f"st_{d}_{hh.replace(':', '')}.jpg"
                im.convert('RGB').save(f'{OUT}/{fn}', quality=90)
                item['stories'].append({'hour': hh, 'media': RAW + fn, 'alt': alt})
        if h:
            hh = h.replace(':', '')
            if e['kind'] == 'carousel':
                slides = CAROSELLI[e['key']]; media = []; alts = []
                for i, s in enumerate(slides):
                    fn = f"car_{e['key']}_{i + 1}.jpg"
                    cslide(s, i, len(slides)).convert('RGB').save(f'{OUT}/{fn}', quality=92)
                    media.append(RAW + fn)
                    t = s.get('title'); t = ' '.join(t) if isinstance(t, list) else t
                    alts.append(f"Slide {i + 1} di {len(slides)}: {t}. " + ' '.join(s.get('body', []) + s.get('pills', []) + s.get('items', []) + ([s['big']] if s.get('big') else []) + ([s['mark']] if isinstance(s.get('mark'), str) else [])))
                link = SITE + e['fb'] + UTM.format(d=d, h=hh, t='carosello')
                item.update(kind='carousel', media=media, alts=alts, text=e['text'], tags=e['tags'], fb_link=link)
            else:
                if e['key'] == 'd_5w30': fr, dur = reel_5w30()
                elif e['key'] == 'd_c2c3': fr, dur = reel_c2c3()
                else: fr, dur = reel_prodotto(e['prod'])
                mp4 = f"reel_{e['key']}.mp4"; jpg = f"reel_{e['key']}.jpg"
                encode(fr, int(dur * FPS), f'{OUT}/{mp4}')
                fr(1.4).convert('RGB').save(f'{OUT}/{jpg}', quality=90)
                if 'prod' in e:
                    p = e['prod']
                    txt = cap_prod(p, e['first']); alt = f"Reel {p['name'][0]}: flacone reale e sigle in scheda {', '.join(p['specs'])}."
                    link = SITE + '/products/' + p['handle'] + UTM.format(d=d, h=hh, t='reel')
                    title = (p['name'][0] + ' ' + p['name'][1].split('·')[0].strip()).replace(' flacone 1 L', '')
                else:
                    txt, alt = e['text'], e['alt']
                    link = SITE + e['fb'] + UTM.format(d=d, h=hh, t='reel')
                    title = txt.split('\n')[0]
                item.update(kind='reel', media=[RAW + mp4], thumb=RAW + jpg, alts=[alt], text=txt, tags=e['tags'], fb_link=link, fb_title=title)
        plan.append(item); print(d, flush=True)
    json.dump(plan, open(ROOT + '/data/' + out_json, 'w'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    build()
