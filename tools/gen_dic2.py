"""Reel prodotto con gancio nuovo + storie ecosistema 15-20/12/2026 (rotazione dopo 4 settimane).
Uso: python3 tools/gen_dic2.py reels | stories"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reel_prodotto as RP
from reel_prodotto import P

NEW = {  # nuova chiave: (base, palette A, palette B, gancio)
 'digitek_b': ('digitek_0w30', 'amber', 'violet', ['0W-30 ACEA C2.', 'Che FIAT serve?']),
 'wr_diesel_b': ('wr_diesel', 'violet', 'amber', ['Diesel A3/B4.', 'Leggi la sigla.']),
 'mannol_ll_b': ('mannol_ll', 'cyan', 'amber', ['504.00 o 507.00?', 'Guarda libretto.']),
 'wr_pure_b': ('wr_pure', 'amber', 'cyan', ['ACEA C2 Mopar.', 'Lo riconosci?']),
 'magnatec_a5_b': ('magnatec_a5', 'violet', 'cyan', ['A5/B5 per Ford?', 'Cerca M2C913.']),
}
for k, (b, pa, pb, hook) in NEW.items():
    t = list(P[b]); t[1], t[2], t[3] = pa, pb, hook; P[k] = tuple(t)

if __name__ == '__main__':
    if sys.argv[1] == 'reels':
        for k in NEW: print(RP.build(k), flush=True)
    else:
        import gen_ecosistema as G
        from pilot_common import save_srgb
        FEED = {'2026-12-15': None, '2026-12-16': ('R', 'digitek_b'), '2026-12-17': ('R', 'wr_diesel_b'), '2026-12-18': ('R', 'mannol_ll_b'),
                '2026-12-19': ('R', 'wr_pure_b'), '2026-12-20': ('R', 'magnatec_a5_b')}
        plan = []; si = 3
        for n, (date, f) in enumerate(sorted(FEED.items())):
            seed = 400 + n * 3
            if f is None:
                a = G.story_serv(si, seed); b = G.story_serv(si + 1, seed + 1); si += 2
            elif date == '2026-12-19':
                a = G.story_recap(f[1], seed); b = G.story_serv(si, seed + 1); si += 1
            else:
                a = G.story_teaser(f[1], 'Stasera alle 18:30', seed); b = G.story_recap(f[1], seed + 1)
            for hour, (im, alt) in (('12:30', a), ('19:00', b)):
                name = f"{date}_{hour.replace(':', '')}.jpg"
                save_srgb(im, f'{G.OUT}/{name}', jpg=True)
                plan.append({'date': date, 'hour': hour, 'media': G.RAW + name, 'alt': alt}); print(name, flush=True)
        json.dump(plan, open(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/data/ecosistema_plan_dic2.json', 'w'), ensure_ascii=False, indent=1)
