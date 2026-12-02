"""Сборка: tilda-ready/ (код для блоков T123) и демо-сайт в корне (index.html и др.) для хостинга."""
import re, pathlib
S=pathlib.Path('src'); O=pathlib.Path('tilda-ready'); R=pathlib.Path('.')
O.mkdir(exist_ok=True)
css=(S/'tm.css').read_text()+"\n"+(S/'add.css').read_text()
fonts='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
'''
head=fonts+"<style>\n"+css+"</style>\n"
js=(S/'shared.js').read_text()
header=(S/'header.html').read_text()
footer=(S/'footer.html').read_text().replace('@@JS@@',js)
pages=['home','about','individual','mentorship','groups','rhythm','contacts']
names={'home':'10-glavnaya-home','about':'11-obo-mne-about','individual':'12-individualno-individual','mentorship':'13-nastavnichestvo-mentorship','groups':'14-krugi-groups','rhythm':'15-marafon-rhythm','contacts':'16-kontakty-contacts'}
(O/'00-head-vstavit-v-HEAD-sayta.html').write_text(head)
(O/'01-shapka-header.html').write_text(header)
(O/'02-podval-footer.html').write_text(footer)
toast='''<div id="demo-note" hidden style="position:fixed;left:50%;bottom:28px;transform:translateX(-50%);z-index:99;max-width:min(520px,92vw);background:#3A2650;color:#F0E6DC;border:1.5px solid #C9A46A;border-radius:16px;padding:16px 20px;font:500 16px/1.5 'Golos Text',sans-serif;box-shadow:0 14px 34px rgba(0,0,0,.45)">Демо-версия: на сайте здесь откроется форма записи (попап Тильды).</div>
<script>(function(){var n=document.getElementById('demo-note'),t;document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#popup:"]');if(!a)return;e.preventDefault();n.hidden=false;clearTimeout(t);t=setTimeout(function(){n.hidden=true;},2600);});})();</script>'''
def fix(t):
    t=re.sub(r'href="/(about|individual|mentorship|groups|rhythm|contacts)(#[^"]*)?"',lambda m:f'href="{m.group(1)}.html{m.group(2) or ""}"',t)
    return t.replace('href="/"','href="index.html"')
titles={'home':'Татьяна Масликова — психолог (демо)','about':'Обо мне (демо)','individual':'Индивидуальная работа (демо)','mentorship':'Наставничество (демо)','groups':'Круги и группы (демо)','rhythm':'Марафон «Найди свой Ритм» (демо)','contacts':'Контакты и запись (демо)'}
for k in pages:
    body=(S/f'page-{k}.html').read_text()
    (O/f'{names[k]}.html').write_text(body)
    out='index.html' if k=='home' else f'{k}.html'
    html=f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>{titles[k]}</title><style>html,body{{margin:0;background:#2B1A3A}}</style>{head}</head><body>{fix(header)}{fix(body)}{fix(footer)}{toast}</body></html>'
    (R/out).write_text(html)
print('built')
