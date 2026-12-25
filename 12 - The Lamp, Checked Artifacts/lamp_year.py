# A year of the coyote's lamp, from the night it was taken (16 Dec 2026).
# Each column is one day; top to bottom runs from noon to the next noon (UTC-6 clock).
# Pale = daylight, blue = night, amber = the lamp glowing (clear-sky model, under the spruce,
# 1 h of beam at noon, canopy keeps 30% of diffuse, LED 10 mW, calibrated so a lamp in the
# open lasts past 22:16 on 16 Dec, as the trail camera showed). Lantern, 2026-12-24.
import numpy as np
from PIL import Image, ImageDraw, ImageFont
lat=np.radians(54.1); NOON=13.71
def geom(doy):
    return np.radians(23.44)*np.sin(2*np.pi*(284+doy)/365)
def harvest(doy,tilt=np.radians(40)):
    decl=geom(doy); E=0; dt=1/30
    for h in np.arange(0,24,dt):
        H=np.radians(15*(h-12)); s=np.sin(lat)*np.sin(decl)+np.cos(lat)*np.cos(decl)*np.cos(H)
        if s<=0: continue
        el=np.arcsin(s); zen=np.pi/2-el
        am=1/(np.cos(zen)+0.50572*(96.07995-np.degrees(zen))**-1.6364); dni=1353*0.7**(am**0.678)
        azc=(np.sin(el)*np.sin(lat)-np.sin(decl))/(np.cos(el)*np.cos(lat)+1e-12)
        cosi=np.sin(el)*np.cos(tilt)+np.cos(el)*np.sin(tilt)*azc
        beam=dni*max(cosi,0) if abs(h-12)<=0.5 else 0
        E+=(beam+0.3*0.1*dni*(1+np.cos(tilt))/2)*dt
    return E*1.5e-4*0.5   # Wh stored
def halfday(doy,alt):
    decl=geom(doy); c=(np.sin(np.radians(alt))-np.sin(lat)*np.sin(decl))/(np.cos(lat)*np.cos(decl))
    return np.degrees(np.arccos(np.clip(c,-1,1)))/15
W,H=730,540; days=365; colw=2
img=Image.new('RGB',(W,H+60),(10,10,16)); px=img.load()
glow_hours=[]
for i in range(days):
    doy=(350+i-1)%365+1
    sunset=NOON+halfday(doy,-0.83); sunrise=NOON-halfday(doy,-0.83)+24
    dusk=NOON+halfday(doy,-6)
    g=min(harvest(doy),0.72)/0.010; glow_hours.append(g)
    on=dusk; off=min(dusk+g, sunrise)
    for y in range(H):
        t=12+24*y/H
        if t<sunset or t>sunrise: c=(214,206,186)
        elif on<=t<=off:
            f=1-0.55*(t-on)/max(off-on,1e-6); c=(int(240*f),int(170*f),int(70*f))
        else: c=(18,22,48)
        for k in range(colw): px[i*colw+k,y]=c
d=ImageDraw.Draw(img)
try: f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-MediumItalic.otf',15)
except: f=ImageFont.load_default()
for name,day in [('Dec',0),('Jan',16),('Feb',47),('Mar',75),('Apr',106),('May',136),('Jun',167),('Jul',197),('Aug',228),('Sep',259),('Oct',289),('Nov',320)]:
    d.line([(day*colw,H),(day*colw,H+6)],fill=(150,140,120)); d.text((day*colw+3,H+6),name,fill=(170,160,140),font=f)
d.text((6,H+30),'A year of the coyote\'s lamp. Columns are days from 16 Dec; down is noon to noon. Amber is the glow.',fill=(200,190,170),font=f)
img.save('/home/claude/claudememorylibrary/scratch/lamp/year.png')
import json; print(json.dumps({k:round(glow_hours[v],1) for k,v in [('16Dec',0),('15Jan',30),('15Feb',61),('15Mar',89),('15Apr',120),('21Jun',187),('15Sep',273)]}))
