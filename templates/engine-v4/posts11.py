import asyncio
from pathlib import Path
from eco2 import *

OUT = Path('/home/claude/build/out11')
DV = 'background:linear-gradient(180deg,rgba(12,9,6,.40) 0%,rgba(12,9,6,0) 13%,rgba(12,9,6,.05) 30%,rgba(12,9,6,.52) 44%,rgba(12,9,6,.66) 70%,rgba(12,9,6,.82) 100%)'

def statrows(items, w=250, fs=120):
    out = ''
    for n, t, d in items:
        out += f'''<div class=row style="align-items:center"><div style="font:300 {fs}px/1 Cormorant;color:{EARTH};width:{w}px;flex:none">{n}</div>
          <div><div class=t style="font-size:38px">{t}</div><div class=d>{d}</div></div></div>'''
    return out

# ---------------- P25 Morrocoy (Mon 28 Dec) ----------------
L1, T1 = 'Venezuela Uncovered', 5
p25 = [
 ('slide01', slide('photo', L1, 1, T1, '''<div class=txt>
  <div class=kick>Falc&oacute;n, Venezuela</div>
  <div class=h style="font-size:118px">The cays of <em>Morrocoy</em></div>
  <div class=p>A national park since 1974.</div></div>''',
  'Source: Wikipedia. Chichiriviche, Falc&oacute;n. Photo: Hiurich G. / Pexels', 'pexels-13448911-chichiriviche.jpg', '50% 55%', veil=DV)),
 ('slide02', slide('cream', L1, 2, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>The park in numbers</div>
   <div class=h style="font-size:100px;margin-bottom:50px">Sea, sand <em>and mangroves</em></div>
   {statrows([('321', 'km&sup2; of protected area', 'Coast, cays and lagoons'), ('4,500', 'hectares of mangroves', 'Four mangrove species'), ('266', 'bird species reported', 'Counted at the Cuare refuge next door')], w=290, fs=110)}
   </div>''',
  'Sources: Wikipedia; EcuRed; International Parks')),
 ('slide03', slide('photo', L1, 3, T1, '''<div class=txt>
  <div class=kick>Islands of sand</div>
  <div class=h style="font-size:112px">Sombrero, Sal, <em>Borracho</em></div>
  <div class=p>Cays reached by boat, a short ride from shore.</div></div>''',
  'Source: Wikipedia. Falc&oacute;n coast. Photo: Daniel Pati&ntilde;o / Pexels', 'pexels-1434406-falcon-beach.jpg', '22% 50%', veil=DV)),
 ('slide04', slide('photo', L1, 4, T1, '''<div class=txt>
  <div class=kick>Getting there</div>
  <div class=num style="font-size:300px">4<small>h</small></div>
  <div class=h style="font-size:88px;margin-top:24px">by road from <em>Caracas</em></div>
  <div class=p>To Tucacas or Chichiriviche, the two gateways.</div></div>''',
  'Source: International Parks. Carabobo coast, on the way. Photo: Hiurich G. / Pexels', 'pexels-13831431-carabobo-coast.jpg', '50% 40%', veil=DV)),
 ('slide05', slide('dark', L1, 5, T1, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Before you go</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Three <em>good habits</em></div>
   <div class=row><div class=n>01</div><div class=t>Hire licensed boats in town</div></div>
   <div class=row><div class=n>02</div><div class=t>The coral is recovering: hands off</div></div>
   <div class=row><div class=n>03</div><div class=t>Look for flamingos at Cuare</div></div>
   <div class=h style="font-size:66px;margin-top:44px;color:{GOLD}"><em>Cayo Sombrero or Cayo Sal?</em></div></div>''',
  'Follow the park rules (Inparques)')),
]

# ---------------- P26 Margarita high season (Wed 30 Dec) ----------------
L2, T2 = 'Venezuela in Motion', 5
p26 = [
 ('slide01', slide('photo', L2, 1, T2, '''<div class=txt>
  <div class=kick>Margarita, holiday season</div>
  <div class=num style="font-size:280px">100<small>%</small></div>
  <div class=h style="font-size:88px;margin-top:24px">hotel occupancy <em>projected</em></div>
  <div class=p>From 19 December to 9 January.</div></div>''',
  'Source: Nueva Esparta Chamber of Commerce via Diario La Calle, 17 Dec 2026. Photo: RITRATTO VISUAL / Pexels', 'pexels-32699745-margarita-lighthouse.jpg', '50% 30%', veil=DV)),
 ('slide02', slide('cream', L2, 2, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>The season in numbers</div>
   <div class=h style="font-size:100px;margin-bottom:50px">Arriving <em>by sea and air</em></div>
   {statrows([('200k', 'visitors expected', 'In December, upper estimate'), ('90k', 'ferry passengers', 'Booked with one shipping line'), ('5,000', 'vehicles', 'Crossing on the same line')], w=290, fs=110)}
   </div>''',
  'Sources: Raquel Uribe, Chamber of Commerce, via Otilca Radio, 12 Dec; Diario La Calle, 17 Dec 2026')),
 ('slide03', slide('photo', L2, 3, T2, '''<div class=txt>
  <div class=kick>Earlier than usual</div>
  <div class=h style="font-size:112px">Full from <em>19 December</em></div>
  <div class=p>The last two peaks began around the 28th.</div></div>''',
  'Source: Diario La Calle, 17 Dec 2026. Pampatar. Photo: Vika Glitter / Pexels', 'pexels-26241556-pampatar.jpg', '50% 50%', veil=DV)),
 ('slide04', slide('photo', L2, 4, T2, '''<div class=txt>
  <div class=kick>Flights</div>
  <div class=h style="font-size:112px">Regular seats <em>sold out</em></div>
  <div class=p>Charters added. Copa full into January.</div></div>''',
  'Source: Diario La Calle, 17 Dec 2026. Nueva Esparta coast. Photo: RITRATTO VISUAL / Pexels', 'pexels-32690921-nueva-esparta.jpg', '50% 50%', veil=DV)),
 ('slide05', slide('dark', L2, 5, T2, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Still to watch</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Read <em>with care</em></div>
   <div class=row><div class=n>01</div><div class=t>Projections, not final counts</div></div>
   <div class=row><div class=n>02</div><div class=t>Power cuts: hotels run generators</div></div>
   <div class=row><div class=n>03</div><div class=t>Holiday rentals more exposed</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Would you spend New Year on Margarita?</em></div></div>''',
  'Sources: Chamber of Commerce of Nueva Esparta; Cahotel via Primicia, 6 Nov 2026')),
]

# ---------------- P27 2027 forecasts (Fri 1 Jan) ----------------
L3, T3 = 'Investment Perspectives', 5
p27 = [
 ('slide01', slide('photo', L3, 1, T3, '''<div class=txt>
  <div class=kick>Venezuela, 2027</div>
  <div class=num style="font-size:280px">13.7<small>%</small></div>
  <div class=h style="font-size:88px;margin-top:24px">growth forecast, <em>led by oil</em></div>
  <div class=p>The call from consultancy Ecoanal&iacute;tica.</div></div>''',
  'Source: Ecoanal&iacute;tica via Infobae / AlbertoNews, 10 Nov 2026. Caracas. Photo: Andy Art and design / Pexels', 'pexels-29518260-caracas-sunset.jpg', '50% 40%', veil=DV)),
 ('slide02', slide('cream', L3, 2, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>GDP growth, 2027</div>
   <div class=h style="font-size:100px;margin-bottom:50px">Three views, <em>one range</em></div>
   {statrows([('13.7%', 'Ecoanal&iacute;tica', 'Forecast, November 2026'), ('7.0%', 'IMF', 'Projection, October 2026'), ('6-10%', 'Official target', 'Finance Ministry and BCV')], w=300, fs=104)}
   </div>''',
  'Sources: Ecoanal&iacute;tica via Infobae; IMF WEO Oct 2026; Finance Ministry and BCV policy agreement')),
 ('slide03', slide('photo', L3, 3, T3, '''<div class=txt>
  <div class=kick>Monthly inflation</div>
  <div class=num style="font-size:300px">3.7<small>%</small></div>
  <div class=h style="font-size:88px;margin-top:24px">in November, <em>from 19.9%</em></div>
  <div class=p>The July peak, per central bank data.</div></div>''',
  'Source: BCV via Bloomberg L&iacute;nea, 17 Dec 2026. El &Aacute;vila. Photo: Juan Carlos Fern&aacute;ndez Alem&aacute;n / Pexels', 'pexels-39879583-avila.jpg', '50% 45%', veil=DV)),
 ('slide04', slide('photo', L3, 4, T3, '''<div class=txt>
  <div class=kick>The bottleneck</div>
  <div class=num style="font-size:300px">13<small>GW</small></div>
  <div class=h style="font-size:88px;margin-top:24px">supply vs <em>15 GW+</em> demand</div>
  <div class=p>Ecoanal&iacute;tica's estimate for the grid.</div></div>''',
  'Source: Ecoanal&iacute;tica via Infobae / AlbertoNews, 10 Nov 2026. Caracas. Photo: Edwin Mijares / Pexels', 'pexels-40492546-caracas-sunset2.jpg', '50% 40%', veil=DV)),
 ('slide05', slide('dark', L3, 5, T3, f'''
  <div style="position:absolute;left:72px;right:72px;top:170px">
   <div class=kick>Our take</div>
   <div class=h style="font-size:112px;margin-bottom:46px">Forecasts, <em>not results</em></div>
   <div class=row><div class=n>01</div><div class=t>Growth leans on oil</div></div>
   <div class=row><div class=n>02</div><div class=t>Power is the main constraint</div></div>
   <div class=row><div class=n>03</div><div class=t>Hotel groups in talks, none named</div></div>
   <div class=h style="font-size:62px;margin-top:44px;color:{GOLD}"><em>Which forecast would you plan on?</em></div></div>''',
  'Sources: Ecoanal&iacute;tica; Fenahoven via Tourinews, 10 Dec 2026. Not investment advice')),
]

POSTS = {'p25': p25, 'p26': p26, 'p27': p27}
async def main():
    for k, v in POSTS.items():
        await render(v, OUT / k)
        sheet(OUT / k, [n for n, _ in v], OUT / f'{k}_sheet.jpg')
asyncio.run(main())
