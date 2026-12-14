import asyncio
from pathlib import Path
from eco2 import *

OUT = Path('/home/claude/build/out10')
DV = 'background:linear-gradient(180deg,rgba(12,9,6,.40) 0%,rgba(12,9,6,0) 13%,rgba(12,9,6,.05) 30%,rgba(12,9,6,.52) 44%,rgba(12,9,6,.66) 70%,rgba(12,9,6,.82) 100%)'

def statrows(items):
    out = ''
    for n, t, d in items:
        out += f'''<div class=row style="align-items:center"><div style="font:300 120px/1 Cormorant;color:{EARTH};width:250px;flex:none">{n}</div>
          <div><div class=t style="font-size:38px">{t}</div><div class=d>{d}</div></div></div>'''
    return out

# ---------------- P22 Los Roques underwater (Mon 21 Dec) ----------------
L1, T1 = 'Venezuela Uncovered', 5
FJ = 'Photo: Fuka jaz / Pexels'
p22 = [
 ('slide01', slide('photo', L1, 1, T1, '''<div class=txt>
  <div class=kick>Los Roques, Venezuela</div>
  <div class=h style="font-size:118px">A park that is mostly <em>sea</em></div>
  <div class=p>More than 80% of it lies under water.</div></div>''',
  f'Source: Wikipedia. Los Roques. {FJ}', 'pexels-18545346-sailboat.jpg', '50% 60%', veil=DV)),
 ('slide02', slide('cream', L1, 2, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Life on the reef</div>
   <div class=h style="font-size:100px;margin-bottom:50px">Counted in <em>the park</em></div>
   {statrows([('61', 'coral species', 'On reefs and around the cays'), ('92', 'bird species', 'Plus about 50 migrants from North America'), ('4', 'sea turtle species', 'Nesting on its beaches')])}
   </div>''',
  'Sources: Wikipedia; Ramsar Sites Information Service')),
 ('slide03', slide('photo', L1, 3, T1, '''<div class=txt>
  <div class=kick>The atoll</div>
  <div class=num style="font-size:300px">2</div>
  <div class=h style="font-size:88px;margin-top:24px">coral barriers, <em>24 and 32 km</em></div>
  <div class=p>Around a shallow lagoon of about 400 km&sup2;.</div></div>''',
  f'Sources: Wikipedia; Ramsar. Gran Roque. {FJ}', 'pexels-16230240-gran-roque.jpg', '50% 50%', veil=DV)),
 ('slide04', slide('photo', L1, 4, T1, '''<div class=txt>
  <div class=kick>Protected since</div>
  <div class=num style="font-size:300px">1972</div>
  <div class=h style="font-size:88px;margin-top:24px">and a <em>Ramsar</em> wetland since 1996</div>
  <div class=p>About 128 km north of La Guaira.</div></div>''',
  f'Sources: Wikipedia; Ramsar site 856. Near Gran Roque. {FJ}', 'pexels-18558367-losroques-aerial.jpg', '50% 35%', veil=DV)),
 ('slide05', slide('dark', L1, 5, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Visit lightly</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Three <em>small habits</em></div>
   <div class=row><div class=n>01</div><div class=t>Keep off the coral</div></div>
   <div class=row><div class=n>02</div><div class=t>Give nesting turtles space</div></div>
   <div class=row><div class=n>03</div><div class=t>Take your rubbish back</div></div>
   <div class=h style="font-size:66px;margin-top:44px;color:{GOLD}"><em>Snorkel, sail or kite?</em></div></div>''',
  'Follow the park rules (Inparques)')),
]

# ---------------- P23 January routes (Wed 23 Dec) ----------------
L2, T2 = 'Venezuela in Motion', 5
def timeline():
    items = [('3 Jan', 'LATAM', 'Santiago de Chile to Caracas, 4 a week'),
             ('12 Jan', 'United', 'Houston to Caracas, daily'),
             ('15 Jan', 'American', 'Miami to Barcelona, 3 a week')]
    out = ''
    for d, a, t in items:
        out += f'''<div class=row style="align-items:center"><div class=lab style="width:200px;flex:none;color:{EARTH}">{d}</div>
          <div><div class=t style="font-size:40px">{a}</div><div class=d>{t}</div></div></div>'''
    return out
p23 = [
 ('slide01', slide('photo', L2, 1, T2, '''<div class=txt>
  <div class=kick>Flying to Venezuela</div>
  <div class=num style="font-size:300px">3</div>
  <div class=h style="font-size:88px;margin-top:24px">new routes in <em>January</em></div>
  <div class=p>From Santiago, Houston and Miami.</div></div>''',
  'Sources: LATAM; United; American Airlines. Caracas. Photo: Andy Art and design / Pexels', 'pexels-29518260-caracas-sunset.jpg', '50% 40%', veil=DV)),
 ('slide02', slide('cream', L2, 2, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Scheduled starts</div>
   <div class=h style="font-size:100px;margin-bottom:56px">Three dates <em>in 2027</em></div>
   {timeline()}
   <div class=p style="font-size:30px;opacity:.75;margin-top:30px">Barcelona is in Anzo&aacute;tegui state. Dates can still move.</div></div>''',
  'Sources: The Clinic, 6 Oct; Aviacionline, 10 Nov; TravelPulse, 16 Oct 2026')),
 ('slide03', slide('photo', L2, 3, T2, '''<div class=txt>
  <div class=kick>International flights</div>
  <div class=num style="font-size:300px">180</div>
  <div class=h style="font-size:88px;margin-top:24px">a week, <em>this December</em></div>
  <div class=p>Up from 103 in October 2025, per ALAV.</div></div>''',
  'Sources: ALAV via El Nacional, 4 Dec 2026; Infobae, 19 Oct 2026. El &Aacute;vila. Photo: Juan Carlos Fern&aacute;ndez Alem&aacute;n / Pexels', 'pexels-39879583-avila.jpg', '50% 45%', veil=DV)),
 ('slide04', slide('photo', L2, 4, T2, '''<div class=txt>
  <div class=kick>Holiday season</div>
  <div class=h style="font-size:112px">Extra flights to <em>Margarita</em></div>
  <div class=p>Airlines report high December demand.</div></div>''',
  'Source: ALAV via Unión Radio, 4 Dec 2026. Margarita. Photo: RITRATTO VISUAL / Pexels', 'pexels-32699745-margarita-lighthouse.jpg', '50% 30%', veil=DV)),
 ('slide05', slide('dark', L2, 5, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Still to watch</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Not yet <em>dated</em></div>
   <div class=row><div class=n>01</div><div class=t>Viva Aerobus to Canc&uacute;n, in 2027</div></div>
   <div class=row><div class=n>02</div><div class=t>JetBlue, interest only</div></div>
   <div class=row><div class=n>03</div><div class=t>Maiquet&iacute;a terminal repairs</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Which route would you fly first?</em></div></div>''',
  'Source: ALAV via El Nacional, 4 Dec 2026')),
]

# ---------------- P24 Visitors and rooms (Fri 25 Dec) ----------------
L3, T3 = 'Investment Perspectives', 5
p24 = [
 ('slide01', slide('photo', L3, 1, T3, '''<div class=txt>
  <div class=kick>Foreign visitors, 2026</div>
  <div class=num style="font-size:280px">1.6<small>m</small></div>
  <div class=h style="font-size:88px;margin-top:24px">arrivals to <em>October</em></div>
  <div class=p>Up 73%, according to the Tourism Ministry.</div></div>''',
  'Source: Tourism Ministry via Venevisi&oacute;n, 7 Dec 2026. Caracas. Photo: Edwin Mijares / Pexels', 'pexels-40492546-caracas-sunset2.jpg', '50% 40%', veil=DV)),
 ('slide02', slide('cream', L3, 2, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>FITVEN 2026, Caracas</div>
   <div class=h style="font-size:100px;margin-bottom:50px">The trade fair <em>in numbers</em></div>
   {statrows([('51', 'countries', 'Taking part, 4 to 6 December'), ('384', 'companies', 'Registered for business meetings'), ('195', 'stands', 'From eight tourism regions')])}
   </div>''',
  'Sources: Venevisi&oacute;n, 7 Dec 2026; TravelDailyNews, 9 Dec 2026')),
 ('slide03', slide('photo', L3, 3, T3, '''<div class=txt>
  <div class=kick>The official goal</div>
  <div class=num style="font-size:300px">2<small>m+</small></div>
  <div class=h style="font-size:88px;margin-top:24px">visitors projected <em>for 2026</em></div>
  <div class=p>A projection, not yet a result.</div></div>''',
  'Source: Tourism Ministry via Venevisi&oacute;n, 7 Dec 2026. Pampatar, Margarita. Photo: Vika Glitter / Pexels', 'pexels-26241556-pampatar.jpg', '50% 50%', veil=DV)),
 ('slide04', slide('photo', L3, 4, T3, '''<div class=txt>
  <div class=kick>Signed 6 December</div>
  <div class=h style="font-size:112px">A deal with <em>UN Tourism</em></div>
  <div class=p>No projects or funding set yet.</div></div>''',
  'Source: TravelDailyNews, 9 Dec 2026. Chichiriviche, Falc&oacute;n. Photo: Hiurich G. / Pexels', 'pexels-13448911-chichiriviche.jpg', '50% 45%', veil=DV)),
 ('slide05', slide('dark', L3, 5, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Our take</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Demand first, <em>then rooms</em></div>
   <div class=row><div class=n>01</div><div class=t>Arrivals: official, not audited</div></div>
   <div class=row><div class=n>02</div><div class=t>Hotel chains visiting, none named</div></div>
   <div class=row><div class=n>03</div><div class=t>Caracas: 26k to 30k bed places</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Which number would you watch in 2027?</em></div></div>''',
  'Sources: Tourism Ministry; Fenahoven via Banca y Negocios. Not investment advice')),
]

POSTS = {'p22': p22, 'p23': p23, 'p24': p24}
async def main():
    for k, v in POSTS.items():
        await render(v, OUT / k)
        sheet(OUT / k, [n for n, _ in v], OUT / f'{k}_sheet.jpg')
asyncio.run(main())
