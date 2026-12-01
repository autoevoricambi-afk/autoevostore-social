"""Tre prototipi da approvare (richiesta di Ivan, 1/12/2026 sera). Nessuna programmazione.
1. Reel prodotto: GM Opel Dexos2 5W-30 (ACTIVE, scorta 1 L e 5 L, ordini recenti; sigle dai tag Shopify).
2. Carosello tecnico: "Va bene per la mia auto?" (domanda ricorrente nei messaggi dei clienti).
3. Contenuto di fiducia: storyboard del Reel "Come prepariamo il tuo ordine" con le riprese da girare (nessun materiale inventato).
Uso: python3 tools/proto_verificati.py -> media/prototipi-verificati/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import ImageDraw
import gen_v2
from gen_v2 import reel_prodotto, cslide, logo, brt_line, W, H, TX, FPS
from proto_dic import canvas, text, marker, pill, bottle, shadow_paste, encode, INK, GREY, YEL, CY, WHITE

OUT = gen_v2.ROOT + '/media/prototipi-verificati'

P_GM = dict(hook=['dexos2 sul', 'libretto della', 'tua Opel?'], mark=0, foto='opel_gm_dexos2_1l',
            name=['GM Opel Dexos2 5W-30', 'flacone 1 L · tanica 5 L'], specs=['ACEA C3', 'GM dexos2', 'MB 229.51', 'MB 229.52'],
            warn=['Non ogni Opel', 'chiede dexos2.'], warn_mark=['Decide il libretto', 'della tua auto.'])

VA_BENE = [
    {'k': 'cover', 'title': ['"Va bene per', 'la mia auto?"'], 'mark': 1, 'sub': 'Ecco come ti rispondiamo.',
     'fotos': ['opel_gm_dexos2_1l', 'castrol_edge_ll3_5w30', 'selenia_wr_5w40_diesel']},
    {'k': 'step', 'num': 1, 'title': ['Ci mandi', 'i dati'], 'body': ['Targa, oppure modello,', 'anno e motore (kW o sigla).'],
     'pills': ['Es. Golf VII · 2016 · 1.6 TDI 105 CV'], 'foot': 'In DM, su eBay o per email.'},
    {'k': 'step', 'num': 2, 'title': ['Cerchiamo', 'la sigla giusta'], 'body': ['La specifica che il costruttore', 'chiede per il tuo motore:', 'categoria ACEA e approvazione.'],
     'pills': ['ACEA C3', 'GM dexos2'], 'foot': 'La gradazione da sola non basta.'},
    {'k': 'step', 'num': 3, 'title': ['Ti rispondiamo', 'con prodotto', 'e formato'], 'body': ['Il prodotto con quella sigla,', 'il formato (1 L o 5 L)', 'e i litri che servono.'],
     'foto': 'opel_gm_dexos2_1l'},
    {'k': 'step', 'num': 4, 'title': ['Se non va bene,', 'te lo diciamo'], 'body': ['Meglio un "no" prima', 'dell\'ordine.'], 'pills': ['Reso entro 14 giorni']},
    {'k': 'recap', 'title': 'In breve', 'items': ['Targa o modello, anno, motore', 'Sigla del costruttore', 'Prodotto, formato e litri', 'Risposta chiara, anche "no"']},
    {'k': 'cta', 'title': ['Hai un dubbio', 'sul tuo olio?'], 'mark': 'Mandaci la targa in DM.', 'body': ['Assistenza lun-ven 9:00-18:00.']},
]

# storyboard fiducia: (tempo, testo a schermo, ripresa da girare)
FIDUCIA = [
    ('0-2 s', ['Il tuo ordine,', 'preparato così.'], 'Mano che prende dallo scaffale il flacone ordinato (ripresa verticale, luce naturale).'),
    ('2-5 s', ['Controlliamo', 'la sigla.'], 'Dito sulla sigla in etichetta; inquadrare anche lotto o data di produzione stampati sul flacone.'),
    ('5-8 s', ['Imballato', 'con cura.'], 'Flacone sigillato messo nella scatola con l\'imbottitura, chiusura con nastro.'),
    ('8-11 s', ['Parte', 'con BRT.'], 'Etichetta BRT sul pacco con nome e indirizzo coperti o sfocati.'),
]


def board(i, t, lines, shot, n):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    logo(im, TX, 250)
    text(d, (W - TX - 230, 262), f'{i}/{n} · {t}', 34, fill=GREY, w='Medium', anchor='ra')
    y = 380
    for j, l in enumerate(lines):
        (marker(im, (TX, y), l, 92) if j == len(lines) - 1 else text(d, (TX, y), l, 92)); y += 112
    box = [TX, y + 40, W - 230, 1300]
    for k in range(box[0], box[2], 40):
        d.line([k, box[1], min(k + 22, box[2]), box[1]], fill=CY, width=5); d.line([k, box[3], min(k + 22, box[2]), box[3]], fill=CY, width=5)
    for k in range(box[1], box[3], 40):
        d.line([box[0], k, box[0], min(k + 22, box[3])], fill=CY, width=5); d.line([box[2], k, box[2], min(k + 22, box[3])], fill=CY, width=5)
    pill(im, box[0] + 30, box[1] + 30, 'RIPRESA REALE DA GIRARE', 36, bg=YEL)
    words = shot.split(' '); row = ''; yy = box[1] + 140
    for wd in words:
        if d.textlength(row + ' ' + wd, font=gen_v2.font(44, 'Medium')) > box[2] - box[0] - 60:
            text(d, (box[0] + 30, yy), row.strip(), 44, w='Medium'); yy += 60; row = ''
        row += ' ' + wd
    text(d, (box[0] + 30, yy), row.strip(), 44, w='Medium')
    return im


def end_card(n):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    logo(im, TX, 250)
    text(d, (W - TX - 230, 262), f'{n}/{n} · 11-14 s', 34, fill=GREY, w='Medium', anchor='ra')
    text(d, (TX, 400), 'Hai un dubbio', 92); text(d, (TX, 512), 'sul tuo olio?', 92)
    marker(im, (TX, 660), 'Mandaci la targa in DM.', 66)
    text(d, (TX, 780), 'Le recensioni dei clienti:', 46, w='Medium')
    text(d, (TX, 840), 'autoevostore.it/pages/recensioni', 46, fill=CY, w='Medium')
    b = bottle('opel_gm_dexos2_1l', 380); shadow_paste(im, b, W - b.width - 260, 920)
    brt_line(im, 1300)
    return im


def build():
    os.makedirs(OUT, exist_ok=True)
    fr, dur = reel_prodotto(P_GM)
    encode(fr, int(dur * FPS), f'{OUT}/p1_reel_gm_dexos2.mp4')
    for t in (0.0, 1.4, 5.5, 8.8, 11.2):
        fr(t).convert('RGB').save(f'{OUT}/p1_frame_{t:04.1f}.jpg', quality=90)
    for i, s in enumerate(VA_BENE):
        cslide(s, i, len(VA_BENE)).convert('RGB').save(f'{OUT}/p2_carosello_{i + 1}.jpg', quality=92)
    n = len(FIDUCIA) + 1
    for i, (t, lines, shot) in enumerate(FIDUCIA):
        board(i + 1, t, lines, shot, n).convert('RGB').save(f'{OUT}/p3_storyboard_{i + 1}.jpg', quality=90)
    end_card(n).convert('RGB').save(f'{OUT}/p3_storyboard_{n}.jpg', quality=90)


if __name__ == '__main__':
    build()
