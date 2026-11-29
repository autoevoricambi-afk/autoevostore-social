"""Storie di servizio/engagement per i giorni di dicembre in cui il feed e' del calendario 'kit tagliando' (1,3,5,8,10,12/12).
Uso: python3 tools/gen_dic3.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_ecosistema as G
from pilot_common import save_srgb
# (data, ora, tipo, valore)
ITEMS = [('2026-12-01', '12:30', 'S', 2), ('2026-12-01', '19:00', 'E', 'Cosa leggi sul libretto?'),
         ('2026-12-03', '12:30', 'S', 3), ('2026-12-03', '19:00', 'E', 'Viscosità o omologazione?'),
         ('2026-12-05', '12:30', 'S', 4),
         ('2026-12-08', '12:30', 'S', 0), ('2026-12-08', '19:00', 'E', 'Sai cosa chiede la tua auto?'),
         ('2026-12-10', '12:30', 'S', 1), ('2026-12-10', '19:00', 'E', 'Quale sigla cerchi per prima?'),
         ('2026-12-12', '12:30', 'S', 2)]
plan = []
for n, (d, h, t, v) in enumerate(ITEMS):
    im, alt = G.story_serv(v, 600 + n * 3) if t == 'S' else G.story_engage(v, 600 + n * 3)
    name = f"{d}_{h.replace(':', '')}.jpg"
    save_srgb(im, f'{G.OUT}/{name}', jpg=True)
    plan.append({'date': d, 'hour': h, 'media': G.RAW + name, 'alt': alt}); print(name, flush=True)
json.dump(plan, open(os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/data/ecosistema_plan_dic3.json', 'w'), ensure_ascii=False, indent=1)
