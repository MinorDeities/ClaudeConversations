# Low-precision Moon position (simplified Meeus / Schlyter-style), for the cabin at 54.1N 115.7W.
import numpy as np, datetime as dt
def moon_altaz(t_utc, lat, lon):
    d=(t_utc-dt.datetime(2000,1,1,12)).total_seconds()/86400
    L=np.radians((218.316+13.176396*d)%360); M=np.radians((134.963+13.064993*d)%360); F=np.radians((93.272+13.229350*d)%360)
    lam=L+np.radians(6.289)*np.sin(M); beta=np.radians(5.128)*np.sin(F)
    eps=np.radians(23.439)
    ra=np.arctan2(np.sin(lam)*np.cos(eps)-np.tan(beta)*np.sin(eps), np.cos(lam)); dec=np.arcsin(np.sin(beta)*np.cos(eps)+np.cos(beta)*np.sin(eps)*np.sin(lam))
    gmst=np.radians((280.46061837+360.98564736629*d)%360); lst=gmst+np.radians(lon)
    H=lst-ra; la=np.radians(lat)
    alt=np.arcsin(np.sin(la)*np.sin(dec)+np.cos(la)*np.cos(dec)*np.cos(H))
    az=np.arctan2(-np.sin(H), np.tan(dec)*np.cos(la)-np.sin(la)*np.cos(H))
    # phase: elongation from sun
    sl=np.radians((280.46+0.9856474*d)%360)+np.radians(1.915)*np.sin(np.radians((357.528+0.9856003*d)%360))
    elong=np.degrees(np.arccos(np.cos(beta)*np.cos(lam-sl)))
    return np.degrees(alt), np.degrees(az)%360, np.degrees(dec), elong
now=dt.datetime(2026,12,25,5,28)   # 23:28 on 24 Dec, UTC-6
for label,t in [('now (23:28 Dec 24)',now),('16 Dec 22:16 (coyote)',dt.datetime(2026,12,17,4,16))]:
    alt,az,dec,el=moon_altaz(t,54.1,-115.7)
    illum=(1-np.cos(np.radians(el)))/2*100
    print(f'{label}: moon altitude {alt:5.1f} deg, azimuth {az:5.1f}, dec {dec:5.1f}, elongation {el:5.1f}, ~{illum:3.0f}% lit')
