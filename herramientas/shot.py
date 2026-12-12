import sys
from playwright.sync_api import sync_playwright
from PIL import Image
f,pre=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for name,vw in [('d',(1280,800)),('m',(390,844))]:
        pg=b.new_page(viewport={'width':vw[0],'height':vw[1]});pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+f,wait_until='load')
        pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')");pg.wait_for_timeout(400)
        pg.screenshot(path=f'{pre}{name}.png',full_page=True)
        print(name,'overflow',pg.evaluate('document.documentElement.scrollWidth>innerWidth'))
    print('errors',errs);b.close()
d=Image.open(f'{pre}d.png');d.resize((640,int(d.height/2))).save(f'{pre}d_s.png')
m=Image.open(f'{pre}m.png');H=2400;parts=[m.crop((0,i,390,min(m.height,i+H))) for i in range(0,m.height,H)]
W=230;c=Image.new('RGB',((W+8)*len(parts),int(H*W/390)),'white')
for k,q in enumerate(parts): c.paste(q.resize((W,int(q.height*W/390))),(k*(W+8),0))
c.save(f'{pre}m_s.png')
