import base64,re
F='/home/claude/midt/fonts/node_modules/@fontsource/'
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
css=''
for w in (700,800):
    css+="@font-face{font-family:'Barlow Condensed';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,b(F+f'barlow-condensed/files/barlow-condensed-latin-{w}-normal.woff2'))
for w in (400,500,600,700):
    css+="@font-face{font-family:'Public Sans';font-weight:%d;src:url(data:font/woff2;base64,%s) format('woff2')}"%(w,b(F+f'public-sans/files/public-sans-latin-{w}-normal.woff2'))
h=open('index.html').read()
h=re.sub(r'<link rel="preconnect"[^>]*>\s*','',h)
h=re.sub(r'<link href="https://fonts.googleapis[^>]*>','<style>'+css+'</style>',h)
open('local.html','w').write(h)
