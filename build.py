import re, pathlib
S=pathlib.Path('src'); O=pathlib.Path('out'); P=pathlib.Path('preview')
O.mkdir(exist_ok=True); P.mkdir(exist_ok=True)
css=(S/'tm.css').read_text()+"\n"+(S/'add.css').read_text()
fonts='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&family=Golos+Text:wght@400;500;600;700&display=swap" rel="stylesheet">
'''
head=fonts+"<style>\n"+css+"</style>\n"
js=(S/'shared.js').read_text()
header=(S/'header.html').read_text()
footer=(S/'footer.html').read_text().replace('@@JS@@',js)
pages={'home':'/','about':'/about','individual':'/individual','mentorship':'/mentorship','groups':'/groups','rhythm':'/rhythm','contacts':'/contacts'}
names={'home':'10-glavnaya-home','about':'11-obo-mne-about','individual':'12-individualno-individual','mentorship':'13-nastavnichestvo-mentorship','groups':'14-krugi-groups','rhythm':'15-marafon-rhythm','contacts':'16-kontakty-contacts'}
(O/'00-head-vstavit-v-HEAD-sayta.html').write_text(head)
(O/'01-shapka-header.html').write_text(header)
(O/'02-podval-footer.html').write_text(footer)
for k in pages:
    body=(S/f'page-{k}.html').read_text()
    (O/f'{names[k]}.html').write_text(body)
    # preview
    def fix(t):
        t=re.sub(r'href="/(about|individual|mentorship|groups|rhythm|contacts)(#[^"]*)?"',lambda m:f'href="{m.group(1)}.html{m.group(2) or ""}"',t)
        t=t.replace('href="/"','href="home.html"')
        return t
    html=f'<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{k}</title><style>html,body{{margin:0;background:#2B1A3A}}</style>{head}</head><body>{fix(header)}{fix(body)}{fix(footer)}</body></html>'
    (P/f'{"home" if k=="home" else k}.html').write_text(html)
print('built')
for f in sorted(O.iterdir()): print(f.name, f.stat().st_size)
