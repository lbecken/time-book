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
def J(f,i): return [x for x in json.load(open(f'{SRC}/cand/{f}.json')) if x['id']==i][0]['page']
# ---- prologue and Part 1 ----
LOC='Library of Congress, Prints and Photographs Division'; NP='Public domain'
def lift(im): return ImageEnhance.Brightness(im).enhance(1.06)
put('earth','img/src/earthday.jpg',2400,'Eastern Hemisphere, Suomi NPP satellite','NASA Goddard Space Flight Center',NP,J('c5','3c'),q=84)
put('stonehenge','img/src/stonehenge.jpg',2300,'Stonehenge, photochrom print, c. 1890-1900',LOC,NP,'https://www.loc.gov/item/2002708089/',crop=(.30,.03,.965,.93))
put('senenmut','img/src/senenmut.jpg',1300,'Astronomical ceiling from the tomb of Senenmut, c. 1473-1458 BC. Facsimile by Charles K. Wilkinson','The Metropolitan Museum of Art, New York','CC0',MET+'544566',crop=(.075,.225,.925,.865),q=88)
put('aztecstone','img/src/aztecstone.jpg',1686,'Coronation Stone of Moctezuma Xocoyotzin, 1503','The Art Institute of Chicago','CC0','https://www.artic.edu/artworks/75644',crop=(.035,.045,.965,.968),q=88)
put('junepage','img/src/junepage.jpg',1500,'Calendar page for June, from a Book of Hours, Rouen, c. 1510','The Cleveland Museum of Art','CC0','https://www.clevelandart.org/art/2011.65.b',crop=(.04,.06,.88,.90),q=86)
put('elevendays','img/src/hogarth.jpg',1500,'William Hogarth, An Election Entertainment, 1755 (detail)','The Metropolitan Museum of Art, New York','CC0',MET+'368373',crop=(.485,.63,.80,.925),q=88)
put('kenyah','img/src/kenyah.jpg',2278,'Two Kenyah people consulting the shadow pole, Sarawak. Platinum print, early 20th century','Wellcome Collection, London',NP,'https://wellcomecollection.org/works/uxynse9t',crop=(.0,.0,.985,.95),q=86)
put('shadowclock','img/src/shadowclock.jpg',1700,'Shadow clock, marble, Thebes, 305-30 BC','The Metropolitan Museum of Art, New York','CC0',MET+'576278',crop=(.08,.12,.98,.92))
put('butterfield','img/src/butterfield.jpg',1500,'Butterfield sundial, France, 1700s','The Cleveland Museum of Art','CC0','https://www.clevelandart.org/art/1942.490',crop=(.18,.12,.84,.94))
put('baboon','img/src/waterbaboon.jpg',1300,'Water clock with a baboon, faience, 664-30 BC','The Metropolitan Museum of Art, New York','CC0',MET+'572126',crop=(.18,.30,.82,.80))
put('winds','img/src/winds1.jpg',1700,'Tower of the Winds, Athens, 19th-century photograph',LOC,NP,'https://www.loc.gov/item/94513366/',crop=(.115,.07,.905,.925),q=86)
put('elephant','img/src/elephant.jpg',2300,'The Elephant Clock, folio from al-Jazari, dated 1315','The Metropolitan Museum of Art, New York','CC0',MET+'451402',crop=(.0,.03,.99,1),q=86)
put('hourglass','img/src/hourglass.jpg',900,'Hourglass, 18th century','The Metropolitan Museum of Art, New York','CC0',MET+'202374')
put('lievens','img/src/lievens.jpg',1200,'Jan Lievens, Philosopher with an Hourglass, 17th century','The Metropolitan Museum of Art, New York','CC0',MET+'392073',crop=(.03,.03,.96,.965))
put('gare','img/src/gare.jpg',1686,'Claude Monet, Arrival of the Normandy Train, Gare Saint-Lazare, 1877','The Art Institute of Chicago','CC0','https://www.artic.edu/artworks/16571',q=88)
put('greenwich','img/src/greenwich.jpg',1500,'Observatory, Greenwich. Half of a stereograph, Keystone View Company, 1904',LOC,NP,'https://www.loc.gov/item/2019637858/',crop=(.108,.045,.498,.875),q=86)
put('atomtrap','img/src/atomtrap.jpg',1500,'A laser cooling experiment: sodium atoms held by six laser beams, 1991','H. Mark Helfer / NIST',NP,'https://www.nist.gov/atomic-clocks/brief-history-atomic-time',q=88)
put('nistf4','img/src/nistf4.jpg',1560,'The caesium fountain clock NIST-F4, Boulder, Colorado','R. Eskalis / NIST',NP,'https://www.nist.gov/atomic-clocks/fountains-atoms-exquisite-timekeepers',q=86)
put('nbs1','img/src/nbs1.jpg',1700,'NBS-1, the first caesium clock of the US National Bureau of Standards','NIST',NP,'https://www.nist.gov/atomic-clocks/brief-history-atomic-time',crop=(.012,.03,.988,.97),q=84)
put('bean','img/src/beancs.jpg',1400,'Vapour cell of an experimental chip-scale optical clock, with a coffee bean','M. Hummon / NIST',NP,'https://www.nist.gov/atomic-clocks/brief-history-atomic-time',q=86)
put('alion','img/src/alion.jpg',2400,'At work on the aluminium-ion clock, NIST, 2025','R. Jacobson / NIST',NP,'https://www.nist.gov/news-events/news/2025/07/nist-ion-clock-sets-new-record-most-accurate-clock-world',q=82)
im=Image.open(f'{SRC}/img/src/fullmoon.jpg').convert('L'); w,h=im.size; a=im.point(lambda v:255 if v>14 else 0).getbbox(); im.crop(a).resize((150,150),Image.LANCZOS).save(f'{B}/images/moon.jpg',quality=88); C['moon']=dict(file='moon.jpg',w=150,h=150,title='Full Moon, Lunar Reconnaissance Orbiter',credit='NASA Goddard Space Flight Center',licence=NP,source='https://images.nasa.gov/details/GSFC_20171208_Archive_e000868')
for id,src,t,bg,w in(('station','r/station_final.png','A station clock with two minute hands (3D illustration)',None,2300),('antikythera','r/anti_final.png','The gears of the Antikythera mechanism, exploded (3D illustration)',N,4200)):
    if not os.path.exists(f'{SRC}/{src}'): src=src.replace('_final','')
    if os.path.exists(f'{SRC}/{src}'): put(id,src,w,t,'Illustration made for this book','Own work','',bg=bg,q=86)
own=dict(lic='Own work for this book',page='')
for id,src,t,bg,w in(('verge','r/verge_final.png','A verge-and-foliot movement, c. 1300 (3D illustration)','white',2000),('flip','r/flip_final.png','Six o\'clock (3D illustration)',None,3300)):
    if not os.path.exists(f'{SRC}/{src}'): src=src.replace('_final','')  # draft render until the final exists
    if os.path.exists(f'{SRC}/{src}'): put(id,src,w,t,'Illustration made for this book','Own work','',bg=bg,q=86)
json.dump(C,open(B+'/images/credits.json','w'),indent=1,ensure_ascii=False)
