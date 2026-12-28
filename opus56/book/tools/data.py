"""data.py outdir eph.bsp eopc04.txt : computed data behind the diagrams of Part 1 (JPL DE421, IERS C04)."""
import sys,json,math
from skyfield.api import load,wgs84,load_file
from skyfield import almanac
out,eph,eop=sys.argv[1:4]; ts=load.timescale(builtin=True); e=load_file(eph); sun,earth,moon=e['sun'],e['earth'],e['moon']; gr=wgs84.latlon(51.4779,0.0)
S=[]; M=[]
for d in range(365):
    t=ts.utc(2027,1,1+d,12); a=(earth+gr).at(t).observe(sun).apparent(); ha,dec,_=a.hadec(); h=ha.hours; h=h-24 if h>12 else h; alt,az,_=a.altaz(); S.append([round(h*60,3),round(dec.degrees,3),round(alt.degrees,3),round(az.degrees,3)])
    M.append(round(float(almanac.moon_phase(e,t).degrees),2))
json.dump(dict(sun=S,moon=M),open(out+'/sky2027.json','w'))
t,y=almanac.find_discrete(ts.utc(2027,1,1),ts.utc(2028,1,1),almanac.moon_phases(e)); print([(a.utc_strftime('%d %b %H:%M'),int(b)) for a,b in zip(t,y) if b in(0,2)])
t,y=almanac.find_discrete(ts.utc(2027,1,1),ts.utc(2028,1,1),almanac.seasons(e)); print([a.utc_strftime('%d %b %H:%M') for a in t])
R=[l.split() for l in open(eop) if l[:1] in '12']; yr={}
for r in R: yr.setdefault(int(r[0]),[]).append(float(r[12])*1000)
hd=open(eop).read().split('\n')[5]; print(hd[:150])
L=[[k,round(sum(v)/len(v),3),len(v)] for k,v in yr.items()]; U=[[round(int(r[0])+(int(r[1])-1)/12+(int(r[2])-1)/365,3),round(float(r[7]),4)] for i,r in enumerate(R) if i%10==0]
json.dump(dict(lod=L,ut1=U),open(out+'/eop.json','w')); print(L[:3],L[-8:],len(U),U[-1],min(U,key=lambda a:a[1]),max(U,key=lambda a:a[1]))
print('eot max',max(S)[0],S.index(max(S)),'min',min(S)[0],S.index(min(S)))
