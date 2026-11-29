# Збирання: python3 build.py -> web.html (GitHub Pages) та index.html (артефакт)
import pathlib
here=pathlib.Path(__file__).parent
t=(here/'tpl.html').read_text().replace('/*DATA*/',(here/'data.json').read_text().replace('<','\\u003c'))
(here/'index.html').write_text(t)
head='''<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png">
<meta name="apple-mobile-web-app-title" content="Мій зал"><meta name="mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#f2f3f0" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#0c0e10" media="(prefers-color-scheme: dark)">
</head>'''
sw='''<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js');
if(navigator.storage&&navigator.storage.persist)navigator.storage.persist();</script></body>'''
(here/'web.html').write_text(t.replace('</head>',head,1).replace('</body>',sw,1))
