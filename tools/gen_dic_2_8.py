"""Sostituzione dei contenuti 2-8/12/2026 ancora nel vecchio stile scuro (autorizzata da Ivan il 1/12).
Stessi orari; i post della campagna kit tagliando (1, 3, 5, 8/12) NON si toccano.
Prodotti verificati su Shopify il 1/12/2026 (ACTIVE, scorta > 0); sigle solo da titolo/tag.
Uso: python3 tools/gen_dic_2_8.py -> media/2026-12-v2/ + data/piano_v2_dic_2_8.json"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_v2
from gen_v2 import build, CAROSELLI

P_LL3 = dict(hook=['VW 504.00', 'e 507.00', 'sul libretto?'], mark=1, foto='castrol_edge_ll3_5w30',
             name=['Castrol EDGE LongLife III', '5W-30 · 1 L'], specs=['ACEA C3', 'VW 504.00', 'VW 507.00', 'Porsche C30'],
             warn=['Non ogni VW', 'chiede queste', 'sigle.'], warn_mark=['Decide il libretto', 'della tua auto.'],
             handle='castrol-edge-longlife-iii-5w-30-olio-motore-originale-vw-audi-seat-skoda-porsche-c30-mb-229-52-acea-c3')
P_KPE = dict(hook=['FIAT 9.55535-S2', 'sul libretto?', 'Leggi la sigla.'], mark=2, foto='selenia_k_pure_energy_5w40',
             name=['Selenia K Pure Energy', '5W-40'], specs=['ACEA C3', 'API SP', 'FIAT 9.55535-S2', '5W-40'],
             warn=['Non ogni FIAT', 'chiede S2.'], warn_mark=['La sigla giusta', 'è sul libretto.'],
             handle='olio-motore-petronas-selenia-k-pure-energy-5w40-4l-acea-c3')
P_AXLE = dict(hook=['Differenziale:', 'che olio', 'ci va?'], mark=2, foto='castrol_transmax_axle_80w90',
              name=['Castrol Transmax Axle', 'EPX 80W-90'], specs=['API GL-5', 'ZF TE-ML 05A', 'MAN 342 M2', '80W-90'],
              warn=['Non è olio', 'motore.'], warn_mark=['Decide il libretto', 'della tua auto.'],
              handle='castrol-transmax-axle-epx-80w90-olio-differenziale-trasmissione-api-gl-5-zf')

CAROSELLI['tre_5w40'] = [
    {'k': 'cover', 'title': ['Tre 5W-40.', 'Tre oli', 'diversi.'], 'mark': 2, 'sub': 'Decide la sigla, non i numeri.',
     'fotos': ['selenia_k_pure_energy_5w40', 'selenia_wr_5w40_diesel', 'petronas_prime_av']},
    {'k': 'step', 'num': 1, 'title': ['Stessa', 'gradazione'], 'big': '5W-40',
     'body': ['Classificazione SAE J300:', 'dice come scorre a freddo e a caldo.'], 'foot': 'Non dice per quale motore è.'},
    {'k': 'step', 'num': 2, 'title': ['Selenia K', 'Pure Energy'], 'pills': ['ACEA C3', 'FIAT 9.55535-S2'],
     'foto': 'selenia_k_pure_energy_5w40', 'body': ['Sigle in scheda:']},
    {'k': 'step', 'num': 3, 'title': ['Selenia WR', 'Diesel'], 'pills': ['ACEA A3/B4', 'FIAT 9.55535-N2/N3'],
     'foto': 'selenia_wr_5w40_diesel', 'body': ['Sigle in scheda:']},
    {'k': 'step', 'num': 4, 'title': ['Petronas', 'Syntium Prime AV'], 'pills': ['ACEA C3', 'MB 229.51 · VW 505.01'],
     'foto': 'petronas_prime_av', 'body': ['Sigle in scheda:']},
    {'k': 'recap', 'title': 'In breve', 'items': ['5W-40 è solo la gradazione', 'Conta la sigla ACEA', "Conta l'approvazione del costruttore", 'Decide il libretto']},
    {'k': 'cta', 'title': ['Quale 5W-40', 'per la tua', 'auto?'], 'mark': 'Mandaci la targa in DM.', 'body': ['Controlliamo noi la sigla giusta.']},
]

PLAN_2_8 = [
    dict(d='2026-12-02', h='18:30', kind='reel', key='p_ll3', prod=P_LL3, tags='#oliomotore #castrol #tagliando',
         first='VW 504.00 e 507.00 sul libretto?',
         s1=('teaser', 'Stasera alle 18:30', ['VW 504.00', 'e 507.00?'], 'castrol_edge_ll3_5w30')),
    dict(d='2026-12-03', h=None, s1=('service', 'assistenza', None), s2=('ask', ['Sai che sigla', 'chiede la', 'tua auto?'])),
    dict(d='2026-12-04', h='18:30', kind='carousel', key='tre_5w40', fb='/pages/omologazioni', tags='#oliomotore #5w40 #tagliando',
         text="Tre 5W-40, tre oli diversi.\n\n5W-40 è la gradazione (classificazione SAE J300): dice come scorre l'olio a freddo e a caldo, non per quale motore è.\n\nTre esempi reali dal nostro catalogo, sigle in scheda:\n• Selenia K Pure Energy 5W-40: ACEA C3 · FIAT 9.55535-S2\n• Selenia WR Diesel 5W-40: ACEA A3/B4 · FIAT 9.55535-N2/N3\n• Petronas Syntium Prime AV 5W-40: ACEA C3 · MB 229.51 · VW 505.01\n\nQuale serve alla tua auto lo decide il libretto. Quale sigla c'è sul tuo?\n\nSalva il post per il prossimo tagliando.",
         s1=('teaser', 'Stasera alle 18:30', ['Tre 5W-40.', 'Tre oli diversi.'], ['selenia_k_pure_energy_5w40', 'selenia_wr_5w40_diesel', 'petronas_prime_av'], 'Nuovo post sul profilo'),
         s2=('ask', ['Che gradazione', 'chiede la', 'tua auto?'])),
    dict(d='2026-12-05', h=None, s1=('service', 'reso', None), s2=('service', 'brt', 'castrol_edge_ll3_5w30')),
    dict(d='2026-12-06', h='18:30', kind='reel', key='p_kpe', prod=P_KPE, tags='#oliomotore #selenia #fiat',
         first='FIAT 9.55535-S2 sul libretto? Leggi la sigla.',
         s1=('teaser', 'Stasera alle 18:30', ['FIAT 9.55535-S2', 'sul libretto?'], 'selenia_k_pure_energy_5w40'),
         s2=('ask', ['Che FIAT', 'guidi?'])),
    dict(d='2026-12-07', h='18:30', kind='reel', key='p_axle', prod=P_AXLE, tags='#differenziale #castrol #80w90',
         first='Differenziale: che olio ci va?',
         s1=('teaser', 'Stasera alle 18:30', ['Differenziale:', 'che olio ci va?'], 'castrol_transmax_axle_80w90'),
         s2=('service', 'europa', None)),
    dict(d='2026-12-08', h=None, s1=('service', 'assistenza', 'selenia_wr_5w40_diesel'), s2=('ask', ['Tagliando', 'in arrivo?', 'Scrivici ora.'], 'Rispondi a questa storia: ti aiutiamo noi.')),
]

if __name__ == '__main__':
    build(PLAN_2_8, 'piano_v2_dic_2_8.json')
