"""Generate the profile's vector identity and responsive project typography.

No raster artwork, external fonts, scripts, or remote rendering services.
"""
from html import escape
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'profile'
OUT.mkdir(parents=True, exist_ok=True)
THEMES = {
 'dark': dict(ink='#F0EEE8', secondary='#A8AFB8', accent='#F67C5C', line='#303B46', face='#F0EEE8', side='#612F28', back='#18232D'),
 'light': dict(ink='#17191C', secondary='#535C66', accent='#B73F28', line='#D1D7DD', face='#232B32', side='#EBA78E', back='#F2F4F6'),
}
STYLE='''<style>
.trace {stroke-dasharray:36 360;animation:trace 12s linear infinite}
.breathe {animation:breathe 9s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
.disc {animation:spin 28s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes trace {to {stroke-dashoffset:-792}}
@keyframes breathe {0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes spin {to {transform:rotate(360deg)}}
@media(prefers-reduced-motion:reduce){.trace,.breathe,.disc{animation:none}}
</style>'''


def text(x,y,value,size=18,color='ink',weight=400,spacing=0,anchor='start',mono=False):
 font='SFMono-Regular, Consolas, Liberation Mono, monospace' if mono else 'Arial, Helvetica, sans-serif'
 return f'<text x="{x}" y="{y}" fill="{C.get(color,color)}" font-family="{font}" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}">{value}</text>'


def path(d,color='line',width=1,fill='none',extra=''):
 return f'<path d="{d}" stroke="{C.get(color,color)}" stroke-width="{width}" fill="{C.get(fill,fill)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def circle(x,y,r,color='line',width=1,fill='none',extra=''):
 return f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{C.get(color,color)}" stroke-width="{width}" fill="{C.get(fill,fill)}" {extra}/>'


def save(name,w,h,body,title,description):
 (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>{STYLE}{body}</svg>\n')


# Arial-BoldMT's actual outlined A at 1000 em, exported with CoreText.
# The same glyph metrics set the front face, baseline, and A-to-r advance.
A_PATH='M718.2617 715.8203 L561.0352 715.8203 L498.5352 553.2227 L212.4023 553.2227 L153.3203 715.8203 L0 715.8203 L278.8086 0 L431.6406 0 Z M452.1484 432.6172 L353.5156 166.9922 L256.8359 432.6172 Z'
A_CONTOURS=[
 [(718.2617,715.8203),(561.0352,715.8203),(498.5352,553.2227),(212.4023,553.2227),(153.3203,715.8203),(0,715.8203),(278.8086,0),(431.6406,0)],
 [(452.1484,432.6172),(353.5156,166.9922),(256.8359,432.6172)],
]
A_CAP=715.8203125
A_ADVANCE=722.16796875
A_DEPTH=(-90,-50)


def monogram():
 # A shallow, solid extrusion; the front remains part of the fixed wordmark.
 # Only the material highlights move, so the letter never leaves its baseline.
 dx,dy=A_DEPTH
 dark=C['ink']=='#F0EEE8'
 stops=('#3C2925','#A56046','#623B30') if dark else ('#9B482E','#D18B68','#A55A3C')
 s=f'<defs><linearGradient id="a-depth" x1="-90" y1="-50" x2="540" y2="716" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{stops[0]}"/><stop offset=".52" stop-color="{stops[1]}"/><stop offset="1" stop-color="{stops[2]}"/></linearGradient></defs>'
 s+='<style>.a-glint{stroke-dasharray:90 2700;animation:a-glint 8s linear infinite}.a-rib{animation:a-rib 8s ease-in-out infinite}@keyframes a-glint{to{stroke-dashoffset:-2790}}@keyframes a-rib{0%,100%{opacity:.12}50%{opacity:.4}}@media(prefers-reduced-motion:reduce){.a-glint,.a-rib{animation:none}}</style>'
 s+=f'<g transform="translate({dx} {dy})">'+path(A_PATH,'side',1,'side','fill-rule="evenodd"')+'</g>'
 for contour in A_CONTOURS:
  for a,b in zip(contour,contour[1:]+contour[:1]):
   d=f'M{a[0]} {a[1]} L{b[0]} {b[1]} L{b[0]+dx} {b[1]+dy} L{a[0]+dx} {a[1]+dy} Z'
   s+=path(d,'none',0,'url(#a-depth)')
 # Six fine copper ribs replace the dense thirty-plane wire mesh.
 for j in range(6,0,-1):
  t=j/7
  s+=f'<g transform="translate({dx*t:.3f} {dy*t:.3f})">'+path(A_PATH,'accent',1.8,'none',f'fill-rule="evenodd" class="a-rib" opacity=".22" style="animation-delay:-{j*.7:.1f}s"')+'</g>'
 s+=path(A_PATH,'ink',.8,'ink','fill-rule="evenodd"')
 s+=path(A_PATH,'accent',3.3,'none','fill-rule="evenodd" class="a-glint" opacity=".75"')
 return s


def first_name(baseline,size,spacing):
 scale=size/1000
 face_x=4-A_DEPTH[0]*scale
 top=baseline-A_CAP*scale
 s=f'<g transform="translate({face_x:.4f} {top:.4f}) scale({scale:.6f})">{monogram()}</g>'
 # Use the font's real glyph advance, including the existing tracking.
 s+=text(face_x+A_ADVANCE*scale+spacing,baseline,'rnav',size,'ink',700,spacing)
 return s


def motif(name):
 s=''
 if name=='notch':
  # Playback / time: an engraved record and a sampled stereo waveform.
  for r in (46,40,34,28,22):s+=circle(90,75,r,'line',.8)
  s+=circle(90,75,15,'accent',1)+circle(90,75,3,'accent',1,'accent')
  s+='<g class="disc">'+path('M90 31 V43 M90 107 V119 M46 75 H58 M122 75 H134','accent',1.5)+'</g>'
  for i in range(23):
   x=160+i*6;h=6+23*abs(math.sin(i*.67))*math.sin((i+1)/24*math.pi)
   s+=path(f'M{x} {75-h:.2f} V{75+h:.2f}','accent' if i%5==0 else 'secondary',1)
 elif name=='carrick':
  # A field note maps into four staged schedule activities.
  for y,w in [(38,54),(49,42),(60,49)]:s+=path(f'M26 {y} H{26+w}','secondary',1.5)
  s+=path('M101 49 H131 L156 75 H178','accent',1.5)
  s+=circle(101,49,2,'accent',1,'accent')
  for i,(x,w) in enumerate([(180,45),(205,62),(241,49),(270,44)]):
   y=32+24*i;s+=f'<rect x="{x}" y="{y}" width="{w}" height="10" rx="2" fill="{C["back"]}" stroke="{C["secondary"]}" stroke-width="1"/>'
   if i<3:s+=path(f'M{x+w} {y+5} H{x+w+8} V{y+29}','line',1)
  s+=path('M165 20 V126 M218 20 V126 M271 20 V126 M324 20 V126','line',.65)
 elif name=='bravia':
  # Focus navigation: the dock is drawn as a measured row of keys.
  for i in range(5):
   x=37+i*55;active=i==2
   s+=f'<rect x="{x}" y="{49 if active else 55}" width="42" height="{48 if active else 36}" rx="7" stroke="{C["accent"] if active else C["secondary"]}" fill="{C["back"]}" stroke-width="{1.4 if active else .7}"/>'
   s+=path(f'M{x+16} 69 L{x+26} 75 L{x+16} 81 Z','accent' if active else 'secondary',1)
  s+=path('M135 27 H159 M135 27 V36 M159 27 V36 M135 119 H159 M135 119 V110 M159 119 V110','accent',1.2)
 else:
  # Satellite / field: nested topographic contours with a sampled plot.
  for j in range(7):
   pts=[]
   for i in range(100):
    a=2*math.pi*i/99;r=20+j*7+5*math.sin(3*a+j*.17)+2*math.sin(7*a)
    pts.append((170+r*1.55*math.cos(a),75+r*.63*math.sin(a)))
   d='M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' Z'
   s+=path(d,'secondary' if j in (2,5) else 'line',.8)
  s+=path('M149 47 L194 55 L187 88 L141 83 Z','accent',1.2)
  s+=circle(170,70,3,'accent',1,'accent')
  s+=path('M170 14 V26 M170 112 V124 M70 70 H82 M258 70 H270','accent',1)
 return s


projects=[
 ('notch','01','Notch Player','macOS / MUSIC &amp; DESKTOP','Notch Player — macOS music companion'),
 ('carrick','02','CARRICK','PYTHON / RAG / INFRASTRUCTURE','CARRICK — field reports to reviewed schedules'),
 ('bravia','03','BRAVIA TV Launcher','ANDROID TV / INTERFACE','BRAVIA TV Launcher — Android TV interface'),
 ('khetify','04','Khetify','REACT NATIVE / APPLIED AI','Khetify — farming-app MVP'),
]
for theme,C in THEMES.items():
 for mobile in (False,True):
  if mobile:
   w,h=640,410
   s=text(0,20,'COMPUTER ENGINEERING',15,'secondary',500,1)
   s+=text(638,20,'NMIMS / MUMBAI',15,'secondary',500,1,'end')
   s+=first_name(164,112,-3.4)
   s+=text(0,294,f'Deshpande<tspan fill="{C["accent"]}">.</tspan>',112,'ink',700,-3.4)
   s+=path('M0 344 H637','line',1)
   s+=text(0,379,'AI / BACKEND / NATIVE APPS',17,'secondary',500,1)
   s+=text(638,379,'andy1924',17,'accent',400,0,'end',True)
  else:
   w,h=1200,552
   s=text(0,25,'COMPUTER ENGINEERING',18,'secondary',500,1.3)
   s+=text(1196,25,'NMIMS / MUMBAI',18,'secondary',500,1.3,'end')
   s+=first_name(222,190,-5.5)
   s+=text(0,430,f'Deshpande<tspan fill="{C["accent"]}">.</tspan>',190,'ink',700,-5.5)
   s+=path('M0 491 H1196','line',1)
   s+=text(0,529,'AI / BACKEND / NATIVE APPS',21,'secondary',500,1.2)
   s+=text(1196,529,'andy1924',20,'accent',400,0,'end',True)
  suffix='-mobile' if mobile else ''
  save(f'masthead-{theme}{suffix}.svg',w,h,s,'Arnav Deshpande.','Computer Engineering at NMIMS, Mumbai. AI, backends, and native apps. The mirrored, animated architectural A forms the first letter of Arnav.')
  # A contact wordmark closes the same visual system as the opening identity.
  w,h=(640,185) if mobile else (1200,220)
  cta=path(f'M0 1 H{w}','line',1)
  cta+=text(0,38,'CONTACT / COLLABORATE',17 if mobile else 18,'secondary',500,1)
  cta+=text(0,143 if mobile else 166,"Let's build<tspan fill=\""+C['accent']+"\">.</tspan>",80 if mobile else 112,'ink',700,-3)
  ax=w-60;ay=93 if mobile else 112
  cta+=path(f'M{ax} {ay} H{ax+44} V{ay+44} M{ax} {ay+44} L{ax+44} {ay}','accent',2.5)
  save(f'contact-{theme}{suffix}.svg',w,h,cta,"Let's build.",'Email Arnav Deshpande about AI, backend, and full-stack engineering opportunities.')
  for name,num,title,category,alt in projects:
   if mobile:
    w,h=640,155
    s='' if name=='notch' else path('M0 1 H640','line',1)+path('M0 1 H32','accent',2)
    s+=text(0,31,num,18,'accent',500,0,mono=True)
    s+=text(0,90,title,44 if name=='bravia' else 49,'ink',700,-1.2)
    s+=text(0,132,category,17,'secondary',500,.5)
    s+=path('M603 64 H631 V92 M604 91 L631 64','accent',2)
   else:
    w,h=1200,170
    s='' if name=='notch' else path('M0 1 H1200','line',1)+path('M0 1 H32','accent',2)
    s+=text(0,80,num,22,'accent',500,0,mono=True)
    s+=text(78,84,title,53,'ink',700,-1.2)
    s+=text(80,126,category,18,'secondary',500,.8)
    s+=f'<g transform="translate(800 3)">{motif(name)}</g>'
    s+=path('M1151 61 H1180 V90 M1151 90 L1180 61','accent',2)
   suffix='-mobile' if mobile else ''
   save(f'{name}-{theme}{suffix}.svg',w,h,s,alt,f'{num}. {alt}. Open the project repository. Decorative linework matches the profile identity.')
print('Built 4 mastheads, 16 project headers, and 4 contact wordmarks.')
