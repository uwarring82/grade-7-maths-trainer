"""Run with Python Playwright and an installed Chromium browser."""
from playwright.sync_api import sync_playwright
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import os
url=(Path(__file__).resolve().parents[1] / 'docs' / 'index.html').as_uri()
with TemporaryDirectory() as tmp, sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_EXECUTABLE'),args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},has_touch=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(url);assert page.locator('.tile').count()==8
 page.locator('#den').select_option('4');page.locator('#fill').fill('2');assert '50 %' in page.locator('#labVal').inner_text()
 stations=page.evaluate('stations'); total=0
 for i,s in enumerate(stations+[page.evaluate('revisit')]):
  for j,t in enumerate(s['tasks']):
   page.goto(f'{url}#wiedersehen/{j+1}' if i==8 else f'{url}#station/{i+1}/{j+1}')
   assert page.locator('h1').inner_text()==t['title']
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'), t['title']
   for k,f in enumerate(t['fields']):
    el=page.locator('#a'+str(k))
    if 'options' in f:el.select_option(f['value'])
    elif f.get('fraction'):el.fill(str(Fraction(str(f['value']))))
    elif f.get('positive'):el.fill((['50','40'] if i==4 else ['50','15'])[k])
    else:el.fill(str(f['value']).replace('.',','))
   if page.locator('#oral').count():page.locator('#oral').check()
   page.locator('#solve button:not([type])').click();assert page.locator('.feed.ok').count(),t['title'];total+=1
 page.goto(url+'#bilanz');assert page.locator('tbody tr').count()==total
 page.goto(url+'#kurzcheck');page.locator('#a0').fill('60');page.locator('#a1').fill('60');page.locator('#a2').select_option('beide');page.locator('#a3').select_option(index=2);page.locator('#solve button:not([type])').click();assert '#station/8/2' in page.locator('#next a').first.get_attribute('href')
 for a,bv,answer in [(56,56,30),(24,24,70),(24,56,1),(50,30,8)]:
  page.goto(url+'#station/5/1');page.reload();page.locator('#oral').check()
  page.locator('#a0').fill(str(a));page.locator('#a1').fill(str(bv));page.locator('#solve button:not([type])').click()
  page.locator('#probe').fill('999');page.locator('#probeBtn').click();assert 'Überarbeite' in page.locator('#help').inner_text()
  page.locator('#solve button:not([type])').click();page.locator('#probe').fill(str(answer));page.locator('#probeBtn').click()
  page.locator('#a0').fill('56');page.locator('#a1').fill('24');page.locator('#solve button:not([type])').click()
  page.locator('#ref0').select_option('ja');page.goto(url+'#bilanz')
  out=page.locator('tbody').inner_text();assert 'Zwischenfrage' in out and '999 (erneut prüfen)' in out and '(richtig)' in out and 'Selbsteinschätzung' in out,out
 page.pdf(path=str(Path(tmp)/'lernzettel.pdf'))
 page.reload();assert page.locator('tbody tr').count()==0
 page.goto(url+'#station/1/3')
 for k,v in enumerate(['7/20','7/20','35']):page.locator('#a'+str(k)).fill(v)
 page.locator('button').first.click();assert 'Dezimalschreibweise' in page.locator('#msg').inner_text()
 page.locator('#a1').fill('0,35');page.locator('button').first.click();assert page.locator('.feed.ok').count()
 page.goto(url+'#station/4/4');page.locator('#angleNumber').fill('161');page.locator('#more').tap()
 assert page.locator('#a0').input_value()=='162'
 page.locator('#less').click();assert page.locator('#a0').input_value()=='161'
 page.locator('#a0').focus();page.keyboard.press('ArrowRight');assert page.locator('#angleNumber').input_value()=='162'
 page.goto(url+'#wiedersehen');assert page.locator('h1').inner_text()=='Im Atelier'
 page.goto(url+'#station/2/1');page.locator('#hint').click();page.locator('#solution').click();assert page.locator('#next a').count()
 page.set_viewport_size({'width':1280,'height':860});page.goto(url);assert page.locator('h1').inner_text()=='Prozentwerkstatt'
 assert not errors, errors
 print(total,'tasks checked; gate, mobile layout, hints, revision, session reset and revisit passed.')
