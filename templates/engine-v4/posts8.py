import asyncio
from pathlib import Path
from eco2 import *

OUT = Path('/home/claude/build/out8')
DV = 'background:linear-gradient(180deg,rgba(12,9,6,.40) 0%,rgba(12,9,6,0) 13%,rgba(12,9,6,.05) 30%,rgba(12,9,6,.52) 44%,rgba(12,9,6,.66) 70%,rgba(12,9,6,.82) 100%)'

# ---------------- P16 Maracaibo (Mon 7 Dec) ----------------
L1, T1 = 'Venezuela Uncovered', 5
def bridge():
    # schematic: low approach viaducts + 5 cable-stayed main spans of 235 m
    piers = ''
    for i in range(6):
        x = 300 + i * 70
        piers += f'<line x1="{x}" y1="250" x2="{x}" y2="120" stroke="{INK}" stroke-width="5"/>'
        for d in (-30, 30):
            piers += f'<line x1="{x}" y1="124" x2="{x+d}" y2="250" stroke="{EARTH}" stroke-width="2"/>'
    return f'''<svg width="936" height="330" viewBox="0 0 936 330">
  <rect x="0" y="262" width="936" height="68" fill="#DCCBB3" opacity=".7"/>
  <path d="M0 262 L300 250 L650 250 L936 262" fill="none" stroke="{INK}" stroke-width="6"/>
  {piers}
  <text x="475" y="306" text-anchor="middle" font-family="Jost" font-weight="500" font-size="24" letter-spacing="3" fill="{INK}">5 MAIN SPANS &times; 235 M</text>
  <text x="0" y="306" font-family="Jost" font-weight="500" font-size="22" letter-spacing="3" fill="{INK}" opacity=".7">SHORE</text>
  <text x="936" y="306" text-anchor="end" font-family="Jost" font-weight="500" font-size="22" letter-spacing="3" fill="{INK}" opacity=".7">SHORE</text>
</svg>'''

p16 = [
 ('slide01', slide('photo', L1, 1, T1, '''<div class=txt>
  <div class=kick>Maracaibo, Zulia</div>
  <div class=h style="font-size:118px">The city on <em>the lake</em></div>
  <div class=p>Over 13,000 km&sup2; of water, open to the Caribbean.</div></div>''',
  'Source: Wikipedia; IAGLR. Maracaibo. Photo: Alejandro J. Paredes P&eacute;rez / Pexels', 'pexels-36769600-maracaibo-lake.jpg', '50% 30%', veil=DV)),
 ('slide02', slide('cream', L1, 2, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>General Rafael Urdaneta Bridge</div>
   <div class=num style="font-size:240px;color:{INK}">8.7<small>km</small></div>
   <div class=h style="font-size:84px;margin:10px 0 60px">across the lake, <em>since 1962</em></div>
   {bridge()}
   <div class=p style="font-size:34px;margin-top:30px">Designed by Italian engineer <b>Riccardo Morandi</b>.</div></div>''',
  'Sources: Structurae; Wikipedia. Diagram is schematic')),
 ('slide03', slide('photo', L1, 3, T1, '''<div class=txt>
  <div class=kick>North to south</div>
  <div class=num style="font-size:300px">210<small>km</small></div>
  <div class=h style="font-size:88px;margin-top:24px">of lake, linked to <em>the sea</em></div>
  <div class=p>A narrow strait opens it to the Gulf of Venezuela.</div></div>''',
  'Source: Wikipedia. Maracaibo. Photo: Alejandro J. Paredes P&eacute;rez / Pexels', 'pexels-36769598-maracaibo-aerial.jpg', '50% 40%', veil=DV)),
 ('slide04', slide('photo', L1, 4, T1, '''<div class=txt>
  <div class=kick>Catatumbo lightning</div>
  <div class=num style="font-size:300px">~250</div>
  <div class=h style="font-size:88px;margin-top:24px">flashes per km&sup2;, <em>every year</em></div>
  <div class=p>A Guinness record, over the south of the lake.</div></div>''',
  'Source: Guinness World Records. Maracaibo. Photo: Alejandro J. Paredes P&eacute;rez / Pexels', 'pexels-36769600-maracaibo-lake.jpg', '58% 12%;background-size:175%', veil=DV)),
 ('slide05', slide('dark', L1, 5, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Why Maracaibo</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Three <em>reasons</em></div>
   <div class=row><div class=n>01</div><div class=t>Morandi's bridge over the water</div></div>
   <div class=row><div class=n>02</div><div class=t>A waterfront on a 210 km lake</div></div>
   <div class=row><div class=n>03</div><div class=t>Lightning up to 300 nights a year</div></div>
   <div class=h style="font-size:66px;margin-top:44px;color:{GOLD}"><em>Bridge, lake or lightning?</em></div></div>''',
  'Sources: Guinness World Records; Structurae; Wikipedia')),
]

# ---------------- P17 BCV Q3 GDP (Wed 9 Dec) ----------------
L2, T2 = 'Venezuela in Motion', 5
def qbars():
    data = [("Q4 2025", 7.07), ("Q1 2026", 2.51), ("Q2 2026", 7.14), ("Q3 2026", 7.42)]
    px = 600 / 7.42
    out = ''
    for q, v in data:
        col = EARTH if q == 'Q3 2026' else '#B9AA94'
        out += f'''<div style="display:flex;align-items:center;margin-bottom:30px">
          <div class=lab style="width:200px;flex:none;color:{INK}">{q}</div>
          <div style="height:70px;width:{v*px:.0f}px;background:{col}"></div>
          <div style="font:300 60px Cormorant;color:{INK};margin-left:20px">{v:.2f}%</div></div>'''
    return out

p17 = [
 ('slide01', slide('photo', L2, 1, T2, '''<div class=txt>
  <div class=kick>Venezuela's economy</div>
  <div class=num style="font-size:300px">+7.42%</div>
  <div class=h style="font-size:88px;margin-top:24px">GDP growth, <em>Q3 2026</em></div>
  <div class=p>Official BCV figure. 22 quarters of growth in a row.</div></div>''',
  'Source: BCV via Finanzas Digital and teleSUR, 12 Nov 2026. Caracas. Photo: Edwin Mijares / Pexels', 'pexels-40492546-caracas-sunset2.jpg', '50% 40%', veil=DV)),
 ('slide02', slide('cream', L2, 2, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>GDP growth, year on year</div>
   <div class=h style="font-size:100px;margin-bottom:64px">Four quarters, <em>one dip</em></div>
   {qbars()}
   <div class=p style="font-size:30px;margin-top:20px;opacity:.75">Bars to scale. Official BCV data.</div></div>''',
  'Source: BCV via Bloomberg L&iacute;nea (18 Aug 2026) and Finanzas Digital (12 Nov 2026)')),
 ('slide03', slide('photo', L2, 3, T2, '''<div class=txt>
  <div class=kick>Fastest sector</div>
  <div class=num style="font-size:300px">+35.75%</div>
  <div class=h style="font-size:88px;margin-top:24px">construction, <em>year on year</em></div>
  <div class=p>Lifted by repairs after the June earthquakes.</div></div>''',
  'Source: BCV via EFE / La Patilla, 13 Nov 2026. Montalb&aacute;n, Carabobo. Photo: Hiurich G. / Pexels', 'pexels-13642997-montalban.jpg', '50% 50%', veil=DV)),
 ('slide04', slide('photo', L2, 4, T2, '''<div class=txt>
  <div class=kick>Hospitality</div>
  <div class=num style="font-size:300px">+8.95%</div>
  <div class=h style="font-size:88px;margin-top:24px">accommodation and <em>food services</em></div>
  <div class=p>Finance and insurance grew 29.29%.</div></div>''',
  'Source: BCV via Finanzas Digital, 12 Nov 2026. Carabobo coast. Photo: Hiurich G. / Pexels', 'pexels-13831431-carabobo-coast.jpg', '50% 50%', veil=DV)),
 ('slide05', slide('dark', L2, 5, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Our take</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Read it <em>with care</em></div>
   <div class=row><div class=n>01</div><div class=t>Growth from a low starting base</div></div>
   <div class=row><div class=n>02</div><div class=t>Rebuilding lifts construction</div></div>
   <div class=row><div class=n>03</div><div class=t>Official data, no oil split yet</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Which sector would you watch?</em></div></div>''',
  'Not investment advice')),
]

# ---------------- P18 Startup capital (Fri 11 Dec) ----------------
L3, T3 = 'Investment Perspectives', 5
def rounds():
    px = 620 / 100
    out = ''
    for name, yr, v, lab, hi in [('Cashea', '2026', 100, '$100m', True), ('Yummy', '2021', 47, '$47m', False), ('Fina', '2026', 1, '$1m', False)]:
        out += f'''<div style="margin-bottom:40px"><div class=lab style="margin-bottom:14px;color:{INK}">{name} &middot; {yr}</div>
          <div style="display:flex;align-items:center"><div style="height:80px;width:{max(v*px,6):.0f}px;background:{EARTH if hi else '#B9AA94'}"></div>
          <div style="font:300 64px Cormorant;color:{INK};margin-left:22px">{lab}</div></div></div>'''
    return out

p18 = [
 ('slide01', slide('photo', L3, 1, T3, '''<div class=txt>
  <div class=kick>Venezuelan startups</div>
  <div class=num style="font-size:300px">$131<small>m</small></div>
  <div class=h style="font-size:88px;margin-top:24px">in venture capital, <em>2026</em></div>
  <div class=p>So far this year, per Venecapital in October.</div></div>''',
  'Source: Venecapital at Startup Venezuela Summit, via 2001 Online, 22 Oct 2026. Caracas. Photo: Andy Art and design / Pexels', 'pexels-29518260-caracas-sunset.jpg', '50% 50%', veil=DV)),
 ('slide02', slide('cream', L3, 2, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Notable rounds, US$</div>
   <div class=h style="font-size:100px;margin-bottom:64px">One round <em>leads</em></div>
   {rounds()}
   <div class=p style="font-size:30px;opacity:.75;margin-top:10px">Bars to scale. Cashea: $40m Series A + $60m Series B.</div></div>''',
  'Sources: Dealroom; The Paypers; Ecosistema, Oct 2026')),
 ('slide03', slide('photo', L3, 3, T3, '''<div class=txt>
  <div class=kick>The pipeline</div>
  <div class=num style="font-size:300px">137</div>
  <div class=h style="font-size:88px;margin-top:24px">active startups, <em>17 sectors</em></div>
  <div class=p>60% founded since 2024. 62.8% based in Caracas.</div></div>''',
  'Source: Venecapital via 2001 Online, Oct 2026. El &Aacute;vila. Photo: Juan Carlos Fern&aacute;ndez Alem&aacute;n / Pexels', 'pexels-39879583-avila.jpg', '50% 45%', veil=DV)),
 ('slide04', slide('photo', L3, 4, T3, '''<div class=txt>
  <div class=kick>Funding gap</div>
  <div class=num style="font-size:300px">29.7%</div>
  <div class=h style="font-size:88px;margin-top:24px">already have <em>outside funding</em></div>
  <div class=p>And 80% of those are raising again.</div></div>''',
  'Source: Venecapital via 2001 Online, Oct 2026. Caracas. Photo: Jorge Kardousli Khabbaze / Pexels', 'pexels-20733321-caracas-green.jpg', '30% 60%', veil=DV)),
 ('slide05', slide('dark', L3, 5, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Our take</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Mapping, <em>not yet deploying</em></div>
   <div class=row><div class=n>01</div><div class=t>One company drives the total</div></div>
   <div class=row><div class=n>02</div><div class=t>Most funds are still scouting</div></div>
   <div class=row><div class=n>03</div><div class=t>Bank credit: 3.4% of GDP</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Who raises the next big round?</em></div></div>''',
  'Sources: Ecosistema; Ecoanal&iacute;tica; Portafolio. Not investment advice')),
]

POSTS = {'p16': p16, 'p17': p17, 'p18': p18}
async def main():
    for k, v in POSTS.items():
        await render(v, OUT / k)
        sheet(OUT / k, [n for n, _ in v], OUT / f'{k}_sheet.jpg')
asyncio.run(main())
