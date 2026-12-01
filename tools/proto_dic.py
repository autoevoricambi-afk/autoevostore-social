"""Prototipi direzione creativa (dicembre 2026) — NON programmati.
Stile: fondo chiaro "officina", testo nero grande, evidenziatore giallo, accento ciano del logo, flaconi reali.
Uso: python3 tools/proto_dic.py [reel1|reel2|carosello|all]
Output: media/prototipi-2026-12/"""
import os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + '/media/prototipi-2026-12'
F = ROOT + '/assets/fonts/'
BG = (243, 240, 233); INK = (17, 17, 17); GREY = (95, 95, 95); YEL = (255, 214, 64); CY = (18, 170, 205); WHITE = (255, 255, 255)
FPS = 24


def font(sz, w='Bold'):
    return ImageFont.truetype(F + f'Poppins-{w}.ttf', sz)


LOGO = Image.open(ROOT + '/assets/logo.png').convert('RGBA')
BRT = Image.open(ROOT + '/assets/brt_logo.png').convert('RGBA')


def bottle(name, h):
    im = Image.open(ROOT + f'/products/{name}.png').convert('RGBA')
    bb = im.getbbox(); im = im.crop(bb)
    w = int(im.width * h / im.height)
    return im.resize((w, h), Image.LANCZOS)


def ease(t):  # 0..1 -> 0..1 easeOutCubic
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def prog(t, a, b):
    return ease((t - a) / (b - a)) if b > a else 1.0


def canvas(W, H):
    im = Image.new('RGBA', (W, H), BG + (255,))
    d = ImageDraw.Draw(im)
    for y in range(0, H, 48):  # griglia leggera, effetto quaderno d'officina
        d.line([(0, y), (W, y)], fill=(232, 228, 219), width=1)
    return im


def put_logo(im, cx, y, w):
    lg = LOGO.crop(LOGO.getbbox()); lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    im.alpha_composite(lg, (int(cx - w / 2), int(y)))


def shadow_paste(im, b, x, y, alpha=1.0):
    sh = Image.new('RGBA', (b.width + 120, 90), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([30, 20, b.width + 90, 70], fill=(0, 0, 0, int(90 * alpha)))
    sh = sh.filter(ImageFilter.GaussianBlur(18))
    im.alpha_composite(sh, (int(x - 60), int(y + b.height - 50)))
    if alpha < 1:
        b = b.copy(); a = b.getchannel('A').point(lambda v: int(v * alpha)); b.putalpha(a)
    im.alpha_composite(b, (int(x), int(y)))


def text(d, xy, s, sz, fill=INK, w='Bold', anchor='la'):
    d.text(xy, s, font=font(sz, w), fill=fill, anchor=anchor)


def marker(im, xy, s, sz, k=1.0, pad=14, w='Bold', color=YEL, anchor='la'):
    """parola con evidenziatore che si 'stende' da sinistra (k 0..1)"""
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox(xy, s, font=font(sz, w), anchor=anchor)
    if k > 0:
        xr = x0 - pad + (x1 - x0 + 2 * pad) * k
        d.rounded_rectangle([x0 - pad, y0 + (y1 - y0) * 0.18, xr, y1 + pad * 0.6], radius=10, fill=color)
    d.text(xy, s, font=font(sz, w), fill=INK, anchor=anchor)
    return x1


def pill(im, x, y, s, sz, k=1.0, bg=WHITE, fg=INK, border=INK):
    d = ImageDraw.Draw(im)
    tw = d.textlength(s, font=font(sz))
    off = int((1 - k) * 60)
    a = int(255 * k)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl = ImageDraw.Draw(layer)
    dl.rounded_rectangle([x - off, y, x - off + tw + 2 * 34, y + sz + 44], radius=22, fill=bg[:3] + (a,), outline=border[:3] + (a,), width=4)
    dl.text((x - off + 34, y + 18), s, font=font(sz), fill=fg[:3] + (a,))
    im.alpha_composite(layer)
    return tw + 68


def encode(frames_fn, n, path, W=1080, H=1920):
    audio = ROOT + '/media/reels-prodotto/_audio_originale.wav'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-']
    if os.path.exists(audio):
        cmd += ['-i', audio, '-shortest', '-c:a', 'aac', '-b:a', '128k']
    cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frames_fn(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait()


# ---------------- REEL 1: prodotto reale (Mobil 1 ESP 5W-30) ----------------
def reel1_frame(t, W=1080, H=1920):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    put_logo(im, W / 2, 120, 250)
    B = bottle('mobil1_esp_5w30', 900)
    if t < 3.2:
        # gancio: testo enorme subito leggibile, flacone che sale da sotto
        text(d, (80, 330), 'BMW, Mercedes', 92)
        text(d, (80, 440), 'e Volkswagen', 92)
        marker(im, (80, 550), 'sulla stessa', 92, k=prog(t, 0.15, 0.7))
        text(d, (80, 660), 'etichetta?', 92)
        y = H - 260 - B.height * 0.80 + (1 - prog(t, 0.0, 0.9)) * 700
        shadow_paste(im, B, W / 2 - B.width / 2, y)
        if t > 1.7:
            k = prog(t, 1.7, 2.3)
            text(d, (W / 2, H - 250), 'Mobil 1 ESP 5W-30 · flacone 1 L', 46, fill=GREY[:3], w='Medium', anchor='ma') if k > 0.5 else None
    elif t < 8.0:
        b2 = bottle('mobil1_esp_5w30', 780)
        mv = prog(t, 3.2, 3.8)
        bx = W / 2 - b2.width / 2 + (W * 0.66 - W / 2) * mv
        shadow_paste(im, b2, bx, H - 300 - b2.height)
        text(d, (80, 300), 'Sulla scheda', 60, fill=GREY[:3], w='Medium')
        text(d, (80, 375), 'quattro sigle:', 80)
        specs = ['ACEA C3', 'BMW LL-04', 'MB 229.52', 'VW 504 / 507']
        for i, s in enumerate(specs):
            a = 3.9 + i * 0.95
            if t > a:
                k = prog(t, a, a + 0.35)
                pill(im, 80, 560 + i * 170, s, 64, k=k, bg=YEL if i == int((t - 3.9) // 0.95) else WHITE)
    elif t < 10.2:
        k = prog(t, 8.0, 8.4)
        text(d, (80, 420), 'Attenzione:', 70, fill=CY)
        text(d, (80, 520), 'non vale per', 92)
        text(d, (80, 630), 'ogni BMW,', 92)
        text(d, (80, 740), 'Mercedes o VW.', 92)
        marker(im, (80, 900), 'Decide la sigla', 76, k=prog(t, 8.6, 9.2))
        text(d, (80, 1000), 'scritta sul tuo libretto.', 76)
        b3 = bottle('mobil1_esp_5w30', 500)
        shadow_paste(im, b3, W - b3.width - 110, 1150, alpha=0.9)
    else:
        text(d, (W / 2, 470), 'Mandaci la targa', 92, anchor='ma')
        text(d, (W / 2, 580), 'in DM', 92, anchor='ma')
        marker(im, (W / 2, 730), 'controlliamo noi la sigla', 62, k=prog(t, 10.4, 11.0), anchor='ma')
        b4 = bottle('mobil1_esp_5w30', 520)
        shadow_paste(im, b4, W / 2 - b4.width / 2, 900)
        br = BRT.resize((150, int(BRT.height * 150 / BRT.width)), Image.LANCZOS)
        im.alpha_composite(br, (120, H - 380))
        text(d, (300, H - 382), 'Spedizione gratuita in Italia 24/48 h', 40, w='Medium')
        text(d, (300, H - 330), 'Reso entro 14 giorni · link in bio', 40, fill=GREY[:3], w='Medium')
    return im


# ---------------- REEL 2: didattico "5W-30, cosa vuol dire?" ----------------
def reel2_frame(t, W=1080, H=1920):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    put_logo(im, W / 2, 120, 250)
    big = font(250)
    parts = ['5', 'W', '-', '30']
    widths = [d.textlength(p, font=big) for p in parts]
    total = sum(widths); x0 = (W - total) / 2; y = 560
    if t < 7.6:
        hl = None
        if 1.6 <= t < 4.6: hl = (0, 1)
        if 4.6 <= t < 7.6: hl = (3,)
        x = x0
        for i, p in enumerate(parts):
            col = INK if (hl is None or i in hl) else (200, 196, 188)
            if hl and i in hl:
                k = prog(t, 1.6 if hl == (0, 1) else 4.6, (1.6 if hl == (0, 1) else 4.6) + 0.35)
                d.rounded_rectangle([x - 6, y + 70, x - 6 + (widths[i] + 12) * k, y + 330], radius=14, fill=YEL)
            d.text((x, y), p, font=big, fill=col)
            x += widths[i]
        if t < 1.6:
            text(d, (W / 2, 380), 'Lo leggi su ogni flacone.', 60, w='Medium', fill=GREY[:3], anchor='ma')
            text(d, (W / 2, 1000), 'Sai cosa vuol dire?', 84, anchor='ma')
        elif t < 4.6:
            text(d, (W / 2, 1000), 'W = Winter (inverno)', 76, anchor='ma')
            text(d, (W / 2, 1110), 'il numero con la W indica', 54, w='Medium', anchor='ma')
            text(d, (W / 2, 1180), 'come scorre l\'olio a freddo:', 54, w='Medium', anchor='ma')
            marker(im, (W / 2, 1290), 'più basso = più fluido', 64, k=prog(t, 2.6, 3.2), anchor='ma')
        else:
            text(d, (W / 2, 1000), 'Il secondo numero', 76, anchor='ma')
            text(d, (W / 2, 1110), 'indica la viscosità', 54, w='Medium', anchor='ma')
            text(d, (W / 2, 1180), 'a temperatura di esercizio', 54, w='Medium', anchor='ma')
            marker(im, (W / 2, 1290), '(100 °C)', 64, k=prog(t, 5.5, 6.0), anchor='ma')
        text(d, (W / 2, H - 300), 'Fonte: classificazione SAE J300', 34, w='Regular', fill=GREY[:3], anchor='ma')
    elif t < 11.0:
        text(d, (80, 300), 'Ma 5W-30', 92)
        x = marker(im, (80, 410), 'da solo', 92, k=prog(t, 7.7, 8.2))
        text(d, (x + 26, 410), 'non basta.', 92)
        a = bottle('castrol_edge_ll3_5w30', 640); b = bottle('petronas_xs_5w30', 640)
        ka = prog(t, 7.8, 8.4); kb = prog(t, 8.4, 9.0)
        shadow_paste(im, a, 150, 650 + (1 - ka) * 400, alpha=max(ka, 0.01))
        shadow_paste(im, b, W - 150 - b.width, 650 + (1 - kb) * 400, alpha=max(kb, 0.01))
        if t > 9.2:
            pill(im, 90, 1360, 'VW 504.00 / 507.00', 40, k=prog(t, 9.2, 9.5))
            pill(im, 610, 1360, 'GM dexos2', 40, k=prog(t, 9.6, 9.9))
        if t > 10.0:
            text(d, (W / 2, 1500), 'Stessa gradazione, sigle diverse.', 50, anchor='ma')
    else:
        text(d, (W / 2, 520), 'Sul libretto cerca', 84, anchor='ma')
        marker(im, (W / 2, 640), 'la sigla del costruttore', 72, k=prog(t, 11.1, 11.6), anchor='ma')
        text(d, (W / 2, 840), 'Non la trovi?', 70, fill=CY, anchor='ma')
        text(d, (W / 2, 940), 'Mandaci la targa in DM.', 70, anchor='ma')
        text(d, (W / 2, 1040), 'La cerchiamo noi.', 70, anchor='ma')
        text(d, (W / 2, H - 340), 'Salva il Reel per il prossimo tagliando', 44, w='Medium', fill=GREY[:3], anchor='ma')
    return im


# ---------------- CAROSELLO: 4 dati prima di ordinare ----------------
def slide(n, W=1080, H=1350):
    im = canvas(W, H); d = ImageDraw.Draw(im)
    put_logo(im, W / 2, 50, 200)
    def num(k):
        d.ellipse([80, 250, 200, 370], fill=INK); text(d, (140, 310), str(k), 70, fill=YEL, anchor='mm')
        text(d, (W - 80, 290), f'{k + 1}/6', 36, fill=GREY[:3], w='Medium', anchor='ra')
    if n == 0:
        text(d, (80, 270), 'Prima di', 110)
        x = marker(im, (80, 400), 'ordinare', 110)
        text(d, (x + 30, 400), "l'olio", 110)
        text(d, (80, 560), '4 dati da avere sotto mano', 56, w='Medium')
        row = ['castrol_edge_ll3_5w30', 'mobil1_esp_5w30', 'petronas_xs_5w30']
        xs = [170, 430, 690]
        for nm, x in zip(row, xs):
            b = bottle(nm, 460); shadow_paste(im, b, x + 110 - b.width / 2, 700)
        pill(im, 80, H - 150, 'Salva il post', 40, bg=YEL)
        text(d, (W - 80, H - 120), 'scorri', 40, fill=GREY[:3], w='Medium', anchor='ra')
    elif n == 1:
        num(1)
        text(d, (80, 430), 'Modello, anno', 92); text(d, (80, 540), 'e motorizzazione', 92)
        text(d, (80, 700), 'Esempio:', 46, fill=GREY[:3], w='Medium')
        pill(im, 80, 770, 'Golf VII · 2016 · 1.6 TDI 105 CV', 50)
        text(d, (80, 980), 'Stesso modello, motori diversi:', 50, w='Medium')
        text(d, (80, 1045), 'l\'olio può cambiare.', 50, w='Medium')
    elif n == 2:
        num(2)
        text(d, (80, 430), 'La viscosità', 92)
        marker(im, (80, 600), '5W-30', 160)
        text(d, (80, 860), 'La trovi sul libretto di uso', 50, w='Medium')
        text(d, (80, 925), 'e manutenzione, alla voce olio motore.', 50, w='Medium')
        text(d, (80, 1050), 'Da sola non basta: guarda il dato 3.', 46, fill=CY)
    elif n == 3:
        num(3)
        text(d, (80, 430), 'La specifica', 92); text(d, (80, 540), 'del costruttore', 92)
        for i, s in enumerate(['VW 504.00 / 507.00', 'GM dexos2', 'FIAT 9.55535-…']):
            pill(im, 80, 700 + i * 125, s, 48, bg=YEL if i == 0 else WHITE)
        b = bottle('castrol_edge_ll3_5w30', 560); shadow_paste(im, b, W - b.width - 90, 690)
        text(d, (80, H - 140), 'È la sigla che decide.', 56)
    elif n == 4:
        num(4)
        text(d, (80, 430), 'Quanto olio', 92); text(d, (80, 540), 'serve', 92)
        text(d, (80, 720), 'Sul libretto cerca la capacità', 54, w='Medium')
        x = marker(im, (80, 800), 'con sostituzione del filtro', 54)
        text(d, (80, 960), 'Così ordini i litri giusti,', 50, w='Medium')
        text(d, (80, 1025), 'senza restare a metà tagliando.', 50, w='Medium')
    else:
        text(d, (80, 300), 'Non trovi', 110); text(d, (80, 430), 'un dato?', 110)
        marker(im, (80, 620), 'Mandaci la targa in DM.', 70)
        text(d, (80, 740), 'Lo cerchiamo noi e ti indichiamo', 50, w='Medium')
        text(d, (80, 805), 'la specifica giusta.', 50, w='Medium')
        br = BRT.resize((150, int(BRT.height * 150 / BRT.width)), Image.LANCZOS)
        im.alpha_composite(br, (80, 1010))
        text(d, (260, 1010), 'Spedizione gratuita in Italia 24/48 h', 42, w='Medium')
        text(d, (260, 1065), 'Reso entro 14 giorni', 42, fill=GREY[:3], w='Medium')
        text(d, (80, H - 120), 'autoevostore.it (link in bio)', 44, fill=CY)
    return im


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if what in ('reel1', 'all'):
        encode(reel1_frame, int(12.5 * FPS), OUT + '/p1_reel_prodotto_mobil1.mp4')
        reel1_frame(1.2).convert('RGB').save(OUT + '/p1_cover.jpg', quality=90)
    if what in ('reel2', 'all'):
        encode(reel2_frame, int(13.5 * FPS), OUT + '/p2_reel_didattico_5w30.mp4')
        reel2_frame(0.8).convert('RGB').save(OUT + '/p2_cover.jpg', quality=90)
    if what in ('carosello', 'all'):
        for i in range(6):
            slide(i).convert('RGB').save(OUT + f'/p3_slide{i + 1}.jpg', quality=92)
    print('ok')
