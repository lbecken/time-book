"""Freeze the open-licence variable fonts into static TTFs so the PDF embeds real, selectable text.
Usage: python make_fonts.py <node_modules/@fontsource-variable> <outdir>"""
import sys,os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
src,out=sys.argv[1:3]
jobs=[]
for sub in('latin','latin-ext'):
    for wd in(62,70,78,86,94,100,108,116,125):
        for wt in ((800,) if wd not in(62,100,125) else (400,500,600,700,800)): jobs.append(('archivo',f'archivo-{sub}-standard-normal',dict(wdth=wd,wght=wt),f'Archivo-{wd}-{wt}-{sub}'))
    jobs.append(('archivo',f'archivo-{sub}-standard-italic',dict(wdth=100,wght=400),f'Archivo-100-400i-{sub}'))
for sub in('latin','latin-ext','greek'):
    for wt,op in((400,11),(600,11),(700,11)): jobs.append(('source-serif-4',f'source-serif-4-{sub}-standard-normal',dict(wght=wt,opsz=op),f'Serif-{wt}-{sub}'))
    jobs.append(('source-serif-4',f'source-serif-4-{sub}-standard-normal',dict(wght=300,opsz=36),f'SerifD-300-{sub}'))
    jobs.append(('source-serif-4',f'source-serif-4-{sub}-standard-normal',dict(wght=600,opsz=48),f'SerifD-600-{sub}'))
    for wt,op,n in((400,11,'Serif-400i'),(600,11,'Serif-600i'),(300,36,'SerifD-300i')): jobs.append(('source-serif-4',f'source-serif-4-{sub}-standard-italic',dict(wght=wt,opsz=op),f'{n}-{sub}'))
def one(j):
    pk,f,ax,name=j
    p=f'{src}/{pk}/files/{f}.woff2'
    if not os.path.exists(p): return 'missing '+p
    t=TTFont(p); ax={k:v for k,v in ax.items() if k in {a.axisTag for a in t['fvar'].axes}}
    t=inst(t,ax); t.flavor=None
    for r in t['name'].names:
        if r.nameID in(1,4,6,16): r.string=name.replace('-','') 
    t.save(f'{out}/{name}.ttf')
from concurrent.futures import ProcessPoolExecutor
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(one,jobs):
            if r: print(r)
    print(len(jobs),'instances')
