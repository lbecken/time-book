"""place.py : turn working files into book images (sized for 250 mm at ~230 dpi) and keep credits.json in step."""
import json,sys,os
from PIL import Image,ImageEnhance; Image.MAX_IMAGE_PIXELS=None
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC=sys.argv[1]; C=json.load(open(B+'/images/credits.json'))
def put(id,src,w,title,credit,lic,page,bg=None,q=84,crop=None,fn=None):
    im=Image.open(f'{SRC}/{src}')
    if crop: W,H=im.size; im=im.crop(tuple(int(a*b) for a,b in zip(crop,(W,H,W,H))))
    if bg is not None and im.mode=='RGBA':
        b=Image.new('RGB',im.size,bg); b.paste(im,mask=im.split()[3]); im=b
    im=im.convert('RGB')
    if bg=='white': im=Image.eval(im,lambda v:255 if v>246 else v) # no grey ghost box on the white page
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    if fn: im=fn(im)
    im.save(f'{B}/images/{id}.jpg',quality=q,optimize=True,progressive=True); C[id]=dict(file=id+'.jpg',title=title,credit=credit,licence=lic,source=page,w=im.width,h=im.height); print(id,im.size,os.path.getsize(f'{B}/images/{id}.jpg')//1000,'kB')
MET='https://www.metmuseum.org/art/collection/search/'
fisk=dict(title='Ancient Courses, Mississippi River Meander Belt (plate 22), 1944',credit='Harold N. Fisk, US Army Corps of Engineers. Scan: Newberry Library, Chicago',licence='Public domain',source='https://archive.org/details/xMM05-49')
for f in('fisk-cover','fisk-spread'): i=Image.open(f'{B}/images/{f}.jpg'); C[f]=dict(file=f+'.jpg',w=i.width,h=i.height,**fisk)
N=(12,15,28)
put('startrails','img/src/startrails.jpg',3900,'Star trails from the International Space Station, July 2025','NASA Johnson Space Center','Public domain','https://images.nasa.gov/details/iss073e0427643',q=80,crop=(.0,.05,1,.95))
put('metzger-night','img/src/metzger.png',1500,'Astronomical table clock, signed by Caspar Behaim, movement probably by Jeremias Metzger, 1568','The Metropolitan Museum of Art, New York','CC0',MET+'209211',bg=N)
put('tableclock','img/src/tableclock.png',1150,'Astronomical table clock, south German, second quarter of the 17th century','The Metropolitan Museum of Art, New York','CC0',MET+'193624',bg='white')
put('mirror','img/src/mirror.png',900,'Mirror clock, Master CR, c. 1565-70','The Metropolitan Museum of Art, New York','CC0',MET+'193609',bg='white')
put('fromanteel','img/src/fromanteel.png',903,'Hooded wall clock with calendar, Ahasuerus Fromanteel, London, c. 1660-65','The Metropolitan Museum of Art, New York','CC0',MET+'205602',bg='white')
put('tompion','img/src/tompion.png',1105,'Pair-case watch, Thomas Tompion, London, 1682-83','The Metropolitan Museum of Art, New York','CC0',MET+'194081',bg='white')
put('compensated','img/src/compensated.jpg',1300,'Two compensated pendulums, coloured engraving','Wellcome Collection, London','Public domain','https://wellcomecollection.org/works/pnmxgvsg')
put('strasbourg','img/src/strasbourg.jpg',1300,'The astronomical clock in Strasbourg Cathedral, lithograph','Wellcome Collection, London','Public domain','https://wellcomecollection.org/works/xbktemwp')
own=dict(lic='Own work for this book',page='')
for id,src,t,bg,w in(('verge','r/verge_final.png','A verge-and-foliot movement, c. 1300 (3D illustration)','white',2000),('flip','r/flip_final.png','Six o\'clock (3D illustration)',None,3300)):
    if not os.path.exists(f'{SRC}/{src}'): src=src.replace('_final','')  # draft render until the final exists
    if os.path.exists(f'{SRC}/{src}'): put(id,src,w,t,'Illustration made for this book','Own work','',bg=bg,q=86)
json.dump(C,open(B+'/images/credits.json','w'),indent=1,ensure_ascii=False)
