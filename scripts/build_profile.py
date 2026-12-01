from pathlib import Path
from html import escape
import re

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/editorial'
OUT.mkdir(parents=True, exist_ok=True)
THEMES={
 'light':dict(bg='#FAF8F2',ink='#22382F',muted='#52665A',line='#D6DDD1',accent='#8F492F',wash='#E9EEDF',panel='#F0F0E6'),
 'dark':dict(bg='#151C19',ink='#F1F2E9',muted='#B4C3B5',line='#38483D',accent='#E4AA87',wash='#27382C',panel='#202D24')
}

def text(x,y,value,size=18,fill='ink',font='sans',weight=400,extra=''):
 families={'sans':'-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif','serif':'Georgia, Times New Roman, serif','mono':'SFMono-Regular, Consolas, Liberation Mono, monospace'}
 return f'<text x="{x}" y="{y}" font-family="{families[font]}" font-size="{size}" font-weight="{weight}" fill="{P.get(fill,fill)}" {extra}>{escape(value)}</text>'

def path(d,stroke='ink',width=2,fill='none',extra=''):
 return f'<path d="{d}" fill="{P.get(fill,fill)}" stroke="{P.get(stroke,stroke)}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def rect(x,y,w,h,fill='panel',r=8,stroke='none'):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{P.get(fill,fill)}" stroke="{P.get(stroke,stroke)}"/>'

def circle(x,y,r,fill='none',stroke='ink',width=2):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{P.get(fill,fill)}" stroke="{P.get(stroke,stroke)}" stroke-width="{width}"/>'

def svg(name,w,h,content,title,desc):
 s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>{content}</svg>\n'
 (OUT/f'{name}-{theme}.svg').write_text(s)

# Retain the approved desk illustration as an unmodified embedded image.
old=(ROOT/'assets/sketchbook/header-animated-light.svg').read_text()
art=re.search(r'data:image/png;base64,([A-Za-z0-9+/=]+)',old).group(1)

for theme,P in THEMES.items():
 # Notebook cover: asymmetrical editorial typography and an illustration plate.
 s=rect(0,0,1200,440,'bg',16)
 s+=path('M40 24 V416','line',1)
 for y in (96,220,344):
  s+=circle(20,y,5,'panel','line',1)
 s+=text(76,45,'ARNAV DESHPANDE',15,'muted','mono',extra='letter-spacing="2"')
 s+=text(1124,45,'FIELD NOTES / 01',14,'muted','mono',extra='text-anchor="end"')
 s+=path('M76 66 H1124','line',1)
 s+=text(76,155,'Curiosity,',73,'ink','serif')
 s+=text(76,233,'put to work.',73,'ink','serif')
 s+=path('M80 254 Q270 246 455 254','accent',3)
 s+=text(78,298,'AI systems. Thoughtful software.',23,'muted')
 s+=text(78,332,'A notebook of things I build, test, and learn.',18,'muted')
 s+=rect(650,88,490,264,'#F5F2E8',12)
 s+='<defs><clipPath id="desk"><rect x="650" y="88" width="490" height="264" rx="12"/></clipPath></defs>'
 s+=f'<g clip-path="url(#desk)"><image x="184" y="-16" width="958" height="479" href="data:image/png;base64,{art}"/></g>'
 s+=text(890,377,'somewhere between an idea and a working build',13,'muted','mono',extra='text-anchor="middle"')
 s+=path('M76 398 H1124','line',1)
 s+=text(76,423,'MUMBAI, INDIA',13,'muted','mono',extra='letter-spacing="1"')
 s+=text(1124,423,'SELECTED WORK / DEC 2026',13,'muted','mono',extra='text-anchor="end" letter-spacing="1"')
 svg('cover',1200,440,s,"Arnav Deshpande — curiosity, put to work.",'AI systems and thoughtful software. An illustrated notebook of projects, research, and open-source work. Mumbai, India. Updated December 2026.')

 def card(name,num,category,drawing,title,desc):
  taglines={
   'notch':('A little room','for music.'),
   'bravia':('A quieter','home screen.'),
   'khetify':('Technology,','closer to the field.'),
   'carrick':('From field notes','to a clearer plan.')
  }
  s=rect(0,0,1200,280,'bg',14)
  s+=text(32,40,num,22,'accent','serif',extra='font-style="italic"')
  s+=text(1168,40,category,18,'muted','mono',extra='text-anchor="end" letter-spacing="1"')
  s+=path('M32 60 H1168','line',1)
  s+=text(40,134,taglines[name][0],43,'ink','serif')
  s+=text(40,188,taglines[name][1],43,'ink','serif')
  for x in range(600,1160,32):
   for y in range(90,240,32): s+=circle(x,y,.8,'line','none',0)
  s+=f'<g transform="translate(470 -14) scale(.88)">{drawing}</g>'
  s+=path('M32 244 H1168','line',1)
  s+=text(32,269,'FROM THE WORKBENCH',16,'muted','mono',extra='letter-spacing="2"')
  s+=path('M1144 263 H1166 M1156 253 L1166 263 L1156 273','accent',2)
  svg(name,1200,280,s,title,desc)

 # Notch Player: a suspended music island over concentric record grooves.
 d=rect(205,83,390,181,'panel',18,'line')
 d+=path('M323 83 V95 Q323 106 335 106 H465 Q477 106 477 95 V83','ink',2,'ink')
 for r in (66,57,48,39): d+=circle(400,184,r,'none','line',1)
 d+=circle(400,184,27,'accent','none',0)+circle(400,184,6,'bg','none',0)
 d+=rect(241,144,78,78,'wash',12)+path('M267 170 L297 183 L267 198 Z','accent',1,'accent')
 d+=path('M486 164 H547 M486 177 H527 M486 204 H506 M527 204 H547','muted',3)
 d+=path('M156 174 Q139 183 156 192 M138 160 Q108 182 138 206','accent',2)
 d+=path('M645 174 Q662 183 645 192 M663 160 Q693 182 663 206','accent',2)
 d+=text(540,282,'a little room for music',18,'accent','serif',extra='font-style="italic"')
 card('notch', '01', 'NATIVE / macOS',d,'Notch Player','A music island above a vinyl record, with playback controls. A conceptual illustration of the macOS project.')

 # TV launcher: framed landscape with a restrained dock and a physical remote.
 d=rect(208,84,380,184,'panel',9,'ink')
 d+=path('M220 240 L295 149 L363 217 L443 130 L576 240 Z','line',1,'wash')
 d+=circle(497,123,17,'accent','none',0)
 d+=text(398,170,'09:41',46,'ink','sans',300,extra='text-anchor="middle"')
 d+=rect(300,218,195,32,'bg',10,'line')
 for x in (320,356,392,428,464): d+=rect(x,225,18,18,'wash',4,'muted')
 d+=path('M354 268 L345 282 H451 L442 268','ink',2)
 d+=rect(636,144,44,120,'panel',20,'muted')+circle(658,178,13,'none','muted',2)+circle(658,178,4,'accent','none',0)
 d+=path('M652 215 H664 M652 228 H664','muted',2)
 d+=text(94,127,'less noise,',20,'accent','serif',extra='font-style="italic"')+text(94,154,'more living.',20,'accent','serif',extra='font-style="italic"')
 card('bravia','02','INTERFACE / ANDROID TV',d,'BRAVIA TV Launcher','A quiet television home screen with a scenic clock, five-app dock, and remote. A conceptual illustration.')

 # Khetify: farm contour lines and a native phone with satellite plot.
 d=path('M94 243 Q174 138 280 208 T506 187 T706 181 M92 264 Q179 161 282 229 T504 210 T708 204 M102 281 Q179 190 278 248 T507 235 T700 229','line',2)
 d+=rect(321,77,158,216,'panel',21,'ink')+rect(334,93,132,183,'bg',11)+rect(375,84,49,5,'ink',2)
 d+=text(346,119,'MY FARM',12,'muted','mono')
 d+=rect(346,133,108,77,'wash',6)
 d+=path('M356 177 L377 145 L410 151 L441 170 L426 199 L382 202 Z','muted',1.5,'wash')
 d+=path('M367 179 L426 183 M376 165 L433 171 M380 193 L421 198','muted',1)
 d+=circle(399,169,5,'accent','bg',2)
 d+=path('M347 229 H422 M347 241 H443 M347 253 H401','muted',3)
 d+=circle(550,126,23,'wash','muted',1)+path('M550 112 V140 M536 126 H564','muted',1)
 d+=text(550,179,'closer to the field',19,'accent','serif',extra='font-style="italic"')
 card('khetify','03','MOBILE / AGRITECH',d,'Khetify','A farm-planning phone interface over contour lines, with a satellite field outline. A conceptual illustration of the MVP.')

 # CARRICK: construction context meets a planner-reviewed schedule.
 d=path('M152 264 V100 M178 264 V100 M148 101 H370 L165 65 L100 101 H148 M165 65 V264 M152 264 L178 238 L152 212 L178 186 L152 160 L178 134 L152 108','muted',2)
 d+=path('M115 264 H213 M323 101 V165 M315 165 Q323 179 331 165','ink',2)
 d+=rect(333,111,298,155,'panel',9,'line')
 d+=path('M350 147 H613 M414 130 V249 M464 157 V249 M514 157 V249 M564 157 V249','line',1)
 for y in (166,193,220,247): d+=path(f'M350 {y} H613','line',1)
 d+=text(350,137,'PLAN / REVIEW',14,'muted','mono')
 for x,y,w in [(428,158,49),(455,185,66),(507,212,63)]: d+=rect(x,y,w,14,'wash',4,'muted')
 d+=circle(606,110,23,'wash','muted',1)+path('M596 110 L603 117 L617 102','accent',3)
 d+=text(353,289,'a planner stays in the loop',18,'accent','serif',extra='font-style="italic"')
 card('carrick','04','APPLIED AI / INFRASTRUCTURE',d,'CARRICK','A construction crane beside a planner-reviewed project schedule. A conceptual illustration of field reports becoming traceable schedule updates.')

print('Generated',len(list(OUT.glob('*.svg'))),'theme-aware editorial assets.')
