import asyncio
from pathlib import Path
from eco2 import *

OUT = Path('/home/claude/build/out9')
DV = 'background:linear-gradient(180deg,rgba(12,9,6,.40) 0%,rgba(12,9,6,0) 13%,rgba(12,9,6,.05) 30%,rgba(12,9,6,.52) 44%,rgba(12,9,6,.66) 70%,rgba(12,9,6,.82) 100%)'

def hbars(rows, maxv, maxpx=600, unit=''):
    out = ''
    for lab, v, txt, hi in rows:
        out += f'''<div style="margin-bottom:40px"><div class=lab style="margin-bottom:14px;color:{INK}">{lab}</div>
          <div style="display:flex;align-items:center"><div style="height:80px;width:{max(v/maxv*maxpx,6):.0f}px;background:{EARTH if hi else '#B9AA94'}"></div>
          <div style="font:300 64px Cormorant;color:{INK};margin-left:22px">{txt}</div></div></div>'''
    return out

# ---------------- P19 Canaima (Mon 14 Dec) ----------------
L1, T1 = 'Venezuela Uncovered', 5
CAN = 'Canaima National Park. Photo: Ederik Palencia Ferreira / Pexels'
YUR = 'San Francisco de Yuruan&iacute;, Bol&iacute;var. Photo: Ederik Palencia Ferreira / Pexels'
p19 = [
 ('slide01', slide('photo', L1, 1, T1, '''<div class=txt>
  <div class=kick>Canaima, Bol&iacute;var</div>
  <div class=h style="font-size:118px">Where the <em>tepuis</em> rise</div>
  <div class=p>About 30,000 km&sup2; of national park in the far southeast.</div></div>''',
  f'Sources: Britannica; Wikipedia. {CAN}', 'pexels-7360544-canaima.jpg', '30% 50%', veil=DV)),
 ('slide02', slide('cream', L1, 2, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Angel Falls, Auy&aacute;n-tepui</div>
   <div class=num style="font-size:240px;color:{INK}">979<small>m</small></div>
   <div class=h style="font-size:84px;margin:10px 0 60px">the world's tallest <em>waterfall</em></div>
   {hbars([('Total drop', 979, '979 m', True), ('Longest single drop', 807, '807 m', False)], 979)}
   <div class=p style="font-size:30px;opacity:.75;margin-top:0">Bars to scale. Best seen from the air.</div></div>''',
  'Sources: Guinness World Records; Britannica')),
 ('slide03', slide('photo', L1, 3, T1, '''<div class=txt>
  <div class=kick>The tepui summits</div>
  <div class=num style="font-size:300px">2<small>bn years</small></div>
  <div class=h style="font-size:88px;margin-top:24px">old, some of <em>the rock</em></div>
  <div class=p>Sandstone formed before South America split from Africa.</div></div>''',
  f'Source: Wikipedia. {YUR}', 'pexels-7360542-yuruani.jpg', '55% 50%', veil=DV)),
 ('slide04', slide('photo', L1, 4, T1, '''<div class=txt>
  <div class=kick>Table mountains</div>
  <div class=num style="font-size:300px">~65%</div>
  <div class=h style="font-size:88px;margin-top:24px">of the park is <em>tepui</em></div>
  <div class=p>Protected since 1962, UNESCO-listed since 1994.</div></div>''',
  f'Sources: Wikipedia; Britannica. {CAN}', 'pexels-7360544-canaima.jpg', '20% 45%;background-size:auto 118%', veil=DV)),
 ('slide05', slide('dark', L1, 5, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>How to see it</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Three <em>ways in</em></div>
   <div class=row><div class=n>01</div><div class=t>By light plane to Canaima</div></div>
   <div class=row><div class=n>02</div><div class=t>By canoe toward Angel Falls</div></div>
   <div class=row><div class=n>03</div><div class=t>On foot, through Pem&oacute;n lands</div></div>
   <div class=h style="font-size:66px;margin-top:44px;color:{GOLD}"><em>Plane, canoe or trek?</em></div></div>''',
  'Sources: Britannica; Wikipedia')),
]

# ---------------- P20 e-visa (Wed 16 Dec) ----------------
L2, T2 = 'Venezuela in Motion', 5
def timeline():
    items = [('Apr 2026', 'Tourist and business visas move online'),
             ('26 Nov', 'Copa flies Panama to Margarita, 3 a week'),
             ('27 Nov', 'Visa for Panamanians dropped'),
             ('4 Dec', '"Visit Margarita" card announced')]
    out = ''
    for d, t in items:
        out += f'''<div class=row style="--acc:{EARTH}"><div class=lab style="width:220px;flex:none;color:{EARTH}">{d}</div><div class=t style="font-size:36px">{t}</div></div>'''
    return out
p20 = [
 ('slide01', slide('photo', L2, 1, T2, '''<div class=txt>
  <div class=kick>Travel to Venezuela</div>
  <div class=num style="font-size:300px">~15<small>days</small></div>
  <div class=h style="font-size:88px;margin-top:24px">for a visa, <em>now online</em></div>
  <div class=p>It used to take about six weeks.</div></div>''',
  'Sources: Fragomen, 9 Apr 2026; EIG, 5 May 2026. Margarita. Photo: RITRATTO VISUAL / Pexels', 'pexels-32699745-margarita-lighthouse.jpg', '50% 30%', veil=DV)),
 ('slide02', slide('cream', L2, 2, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Getting in</div>
   <div class=h style="font-size:100px;margin-bottom:56px">Four steps <em>in 2026</em></div>
   {timeline()}
   <div class=p style="font-size:30px;opacity:.75;margin-top:30px">Card cost and rules not yet published.</div></div>''',
  'Sources: Fragomen; El Diario; EFE via El Comercio; Confirmado')),
 ('slide03', slide('photo', L2, 3, T2, '''<div class=txt>
  <div class=kick>The e-visa</div>
  <div class=num style="font-size:300px">1<small>year</small></div>
  <div class=h style="font-size:88px;margin-top:24px">validity, <em>multiple entry</em></div>
  <div class=p>Applied for online, delivered by email.</div></div>''',
  'Sources: Fragomen; KPMG. Pampatar, Margarita. Photo: Vika Glitter / Pexels', 'pexels-26241556-pampatar.jpg', '50% 50%', veil=DV)),
 ('slide04', slide('photo', L2, 4, T2, '''<div class=txt>
  <div class=kick>Panama, Margarita</div>
  <div class=num style="font-size:300px">3<small>a week</small></div>
  <div class=h style="font-size:88px;margin-top:24px">Copa flights to <em>the island</em></div>
  <div class=p>And no visa for Panamanians since 27 Nov.</div></div>''',
  'Sources: El Diario, 27 Nov 2026; EFE. Gran Roque. Photo: Maria Isabella Bernotti / Pexels', 'pexels-2570473-gran-roque-beach.jpg', '50% 50%', veil=DV)),
 ('slide05', slide('dark', L2, 5, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Before you fly</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Check <em>three things</em></div>
   <div class=row><div class=n>01</div><div class=t>If your passport needs a visa</div></div>
   <div class=row><div class=n>02</div><div class=t>The current fee, still unconfirmed</div></div>
   <div class=row><div class=n>03</div><div class=t>Carry a printed copy</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Would an easier visa change your plans?</em></div></div>''',
  'Sources: Fragomen; KPMG; EIG. Rules can change: check official channels')),
]

# ---------------- P21 Oil-town hotels (Fri 18 Dec) ----------------
L3, T3 = 'Investment Perspectives', 5
p21 = [
 ('slide01', slide('photo', L3, 1, T3, '''<div class=txt>
  <div class=kick>El Tigre, Anzo&aacute;tegui</div>
  <div class=num style="font-size:300px">87%</div>
  <div class=h style="font-size:88px;margin-top:24px">hotel occupancy, <em>Oct 2026</em></div>
  <div class=p>Eurobuilding El Tigre, up from 35% a year earlier.</div></div>''',
  'Source: Eurobuilding Hotels Group via Bloomberg, 3 Nov 2026. Caracas. Photo: Edwin Mijares / Pexels', 'pexels-40492546-caracas-sunset2.jpg', '50% 40%', veil=DV)),
 ('slide02', slide('cream', L3, 2, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Hotel occupancy</div>
   <div class=h style="font-size:100px;margin-bottom:56px">Oil town vs <em>the country</em></div>
   {hbars([('Eurobuilding El Tigre, Oct 2026', 87, '87%', True), ('Same hotel, Oct 2025', 35, '35%', False), ('Fenahoven average, Mar 2026', 32, '32%', False)], 87, 560)}
   <div class=p style="font-size:30px;opacity:.75;margin-top:0">Bars to scale. Company and industry figures.</div></div>''',
  'Sources: Bloomberg via La Rep&uacute;blica, 3 Nov 2026; Fenahoven via Finanzas Digital, 15 Apr 2026')),
 ('slide03', slide('photo', L3, 3, T3, '''<div class=txt>
  <div class=kick>Housing follows</div>
  <div class=num style="font-size:300px">+33%</div>
  <div class=h style="font-size:88px;margin-top:24px">furnished rents in <em>El Tigre</em></div>
  <div class=p>Since January, as oil service firms arrive.</div></div>''',
  'Source: Bloomberg via La Rep&uacute;blica, 3 Nov 2026. Maracaibo. Photo: Alejandro J. Paredes P&eacute;rez / Pexels', 'pexels-36769598-maracaibo-aerial.jpg', '50% 40%', veil=DV)),
 ('slide04', slide('photo', L3, 4, T3, '''<div class=txt>
  <div class=kick>Refurbish first</div>
  <div class=num style="font-size:260px">$0.5&ndash;1<small>m</small></div>
  <div class=h style="font-size:84px;margin-top:24px">to update a <em>3-star hotel</em></div>
  <div class=p>Under 100 rooms, per Fenahoven's estimate.</div></div>''',
  'Source: Fenahoven via Finanzas Digital, 24 Nov 2026. Caracas. Photo: Jorge Kardousli Khabbaze / Pexels', 'pexels-20733321-caracas-green.jpg', '30% 60%', veil=DV)),
 ('slide05', slide('dark', L3, 5, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Our take</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Rooms follow <em>the rigs</em></div>
   <div class=row><div class=n>01</div><div class=t>Business travel fills rooms first</div></div>
   <div class=row><div class=n>02</div><div class=t>Updating beats building, for now</div></div>
   <div class=row><div class=n>03</div><div class=t>Power and water add to costs</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Which city would you renovate in?</em></div></div>''',
  'Sources: Bloomberg; Fenahoven. Not investment advice')),
]

POSTS = {'p19': p19, 'p20': p20, 'p21': p21}
async def main():
    for k, v in POSTS.items():
        await render(v, OUT / k)
        sheet(OUT / k, [n for n, _ in v], OUT / f'{k}_sheet.jpg')
asyncio.run(main())
