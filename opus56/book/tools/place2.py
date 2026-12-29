"""place2.py <scratch> [id ...] : the pictures of Parts 2 to 7. Same job as place.py, one line per picture."""
import json,sys,os
from PIL import Image,ImageOps; Image.MAX_IMAGE_PIXELS=None
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC=sys.argv[1]; ONLY=set(sys.argv[2:]); J=B+'/images/credits.json'; C=json.load(open(J))
MET,AIC,LOC,WEL,NASA='The Metropolitan Museum of Art, New York','The Art Institute of Chicago','Library of Congress, Washington','Wellcome Collection, London','NASA'
P0,CC0,BY='Public domain','CC0','CC BY 4.0'; m='https://www.metmuseum.org/art/collection/search/'; a='https://www.artic.edu/artworks/'; l='https://www.loc.gov/pictures/item/'; w='https://wellcomecollection.org/works/'; na='https://images.nasa.gov/details/'
OWN=('Illustration made for this book','Own work','')
# id, file under scratch, width px, title, credit, licence, page, options
T=[
('slit','r/slit.jpg',3600,'After Johannes Vermeer, Study of a Young Woman, c. 1665–67, stretched for this book',MET,CC0,m+'437879',{}),
('maid','img/src2/maid.jpg',1700,'Johannes Vermeer, A Maid Asleep, c. 1656–57',MET,CC0,m+'437878',{}),
('fibres','img/src2/fibres.jpg',2300,'Fibre tracts of a healthy adult brain','Henrietta Howells, NatBrainLab / Wellcome Collection',BY,w+'gqxb3v3s',{}),
('cave','img/src2/cave.jpg',2300,'Inside Choy Cave, Mexico, 1880s or 1890s',LOC,P0,l+'2016797548/',dict(crop=(.09,.06,.93,.94))),
('flyeye','img/src2/flyeye.jpg',1500,'Head of a drone fly, from Robert Hooke, Micrographia, 1665',WEL,BY,w+'pcnm6g5z',dict(crop=(.03,.03,.92,1))),
('horse','img/src2/horse.jpg',2300,'Eadweard Muybridge, “Sallie Gardner” running, Palo Alto, June 1878',LOC,P0,l+'97502309/',{}),
('bird','img/src2/bird.jpg',1800,'Étienne-Jules Marey, Bird in Flight, 1886',MET,CC0,m+'286544',{}),
('seurat','img/src2/seurat.jpg',1686,'Georges Seurat, A Sunday on La Grande Jatte, 1884–86',AIC,CC0,a+'27992',{}),
('broadway','img/src2/broadway.jpg',2296,'Lunch hour on lower Broadway, New York, 1892',LOC,P0,l+'2015645126/',dict(crop=(.0955,.5,.4925,.868))),
('vishnu','img/src2/vishnu.jpg',1800,'Vishnu on the serpent Ananta, with Lakshmi and Brahma, chromolithograph',WEL,P0,w+'ycr73tez',{}),
# Part 3
('canyon','img/src2/canyon2.jpg',3900,'Grand Canyon of Arizona from Hermit Rim Road, photochrom print, c. 1907',LOC,P0,l+'2016802650/',dict(crop=(.03,.03,.965,.985),q=78)),
('cmb','img/src2/cmb.jpg',3600,'The cosmic microwave background, all-sky map by the Planck satellite, 2013','ESA and the Planck Collaboration / NASA',P0,na+'PIA16873',dict(q=80)),
('xdf','img/src2/xdf.jpg',2382,'The Hubble eXtreme Deep Field','NASA / ESA',P0,na+'GSFC_20171208_Archive_e001651',{}),
('oldstars','img/src2/oldstars.jpg',1280,'Stars of the Milky Way’s oldest generation in a globular cluster','NASA / ESA, Hubble Space Telescope',P0,na+'hubble-checks-out-a-home-for-old-stars_235216596',{}),
('young','r/young_stars.jpg',2250,'The young Earth and Moon (3D illustration)',*OWN,dict(q=84)),
('hands','r/hands_final.jpg',2300,'Hand stencils on a cave wall (digital illustration)',*OWN,dict(q=84)), ('skel','r/skel.jpg',1900,'A skeleton leaning on a spade, line engraving by J. Tinney after Vesalius, 1743 (cleaned and tinted)',WEL,P0,w+'vps64e7e',{}), ('hearts','r/hearts.jpg',1400,'The anatomy of the heart, engraving, 1686 (cleaned)',WEL,P0,w+'mfxyugry',{}), ('tort','r/tort.jpg',1300,'Tortoise, from a plate of six species, engraving, c. 1778 (cleaned)',WEL,P0,w+'s7ej4278',{}), ('giza','img/src2/giza.jpg',2000,'The pyramids near Cairo, photochrom print, c. 1890–1910',LOC,P0,l+'2017658152/',dict(crop=(.02,.02,.98,.98))), ('flash','img/src2/flash.jpg',1300,'A flash of lightning, US Office of War Information, 1942',LOC,P0,l+'2017693682/',dict(crop=(.08,.115,.905,.88))), ('mwcore','img/src2/mwcore.jpg',2400,'The centre of the Milky Way in infrared light, Spitzer Space Telescope','NASA / JPL-Caltech',P0,na+'PIA13932',{}), ('antedil','img/src2/antedil.jpg',2200,'Animals and plants before the Flood, engraving, 19th century',WEL,P0,w+'bb2262yc',{}),
('mammoth','img/src2/mammoth.jpg',1500,'A mammoth engraved on a piece of tusk, from La Madeleine, France',WEL,P0,w+'ys5agm3j',dict(crop=(.09,.18,.93,.78))),
('ideal','img/src2/ideal.jpg',1800,'An ideal landscape in the Quaternary epoch, wood engraving, 19th century',WEL,P0,w+'t8p5jcgd',{}),
('haeckel','img/src2/haeckel.jpg',1400,'Ernst Haeckel, Pedigree of Man, from The Evolution of Man',WEL,P0,w+'f2mc8dzd',{}),
('stromato','img/src2/stromato.jpg',2000,'Section through a fossil stromatolite','NASA Ames Research Center',P0,na+'ARC-2002-ACD02-0116-20',{}),
('biface','img/src2/biface.jpg',1200,'Hand axe, Egypt, c. 400,000–240,000 BC',MET,CC0,m+'573096',{}), ('tumbiana','img/src2/tumbiana.jpg',1500,'Tumbiana stromatolite, Western Australia','NASA / JPL-Caltech',P0,na+'PIA24240',{}), ('ide2','img/src2/ide2.jpg',1700,'Ideal scene in the Lower Cretaceous, with Iguanodon and Megalosaurus, wood engraving, 19th century',WEL,P0,w+'z7auazav',dict(crop=(.02,.02,.98,.9))),
# Part 4
('smacs','img/src2/smacs.jpg',1960,'Galaxy cluster SMACS 0723, Webb’s first deep field, 2022','NASA / ESA / CSA / STScI',P0,na+'webb_first_deep_field',dict(q=88)),
('newton','img/src2/newton.jpg',1400,'Sir Isaac Newton, mezzotint after J. Smith, 1712, after Sir Godfrey Kneller, 1702',WEL,P0,w+'ajb72v4g',dict(crop=(.05,.035,.95,.86))),
('einstein','img/src2/einstein.jpg',1143,'Albert Einstein, 1931, photographed by Doris Ulmann',LOC,P0,l+'96522310/',dict(crop=(.135,.075,.885,.865))),
('bergson','img/src2/bergson.jpg',1400,'Henri Bergson, Bain News Service',LOC,P0,l+'2014718527/',dict(crop=(.04,.05,.93,.965))),
('kellys','img/src2/kellys.jpg',1800,'Mark and Scott Kelly at the Johnson Space Center, January 2015','NASA / JSC',P0,na+'jsc2015e004212',{}),
('earthrise26','img/src2/earthrise26.jpg',3000,'The Earth behind the Moon, from Artemis II, April 2026','NASA / JSC',P0,na+'art002e009286',{}),
('limb26','img/src2/limb26.jpg',2600,'The Moon and the Earth, from Artemis II, April 2026','NASA / JSC',P0,na+'art002e021110',{}),
('fisk7','img/fisk/f7.jpg',3000,'Ancient courses of the Mississippi River meander belt, plate 22, sheet 7, by Harold N. Fisk, 1944','Mississippi River Commission, US Army Corps of Engineers',P0,'https://biotech.law.lsu.edu/climate/mississippi/fisk/fisk.htm',dict(crop=(.255,.03,.965,.622),q=84)),
('fisk9','img/fisk/f9.jpg',3000,'Ancient courses of the Mississippi River meander belt, plate 22, sheet 9, by Harold N. Fisk, 1944','Mississippi River Commission, US Army Corps of Engineers',P0,'https://biotech.law.lsu.edu/climate/mississippi/fisk/fisk.htm',dict(crop=(.23,.40,.94,.97),q=84)),
('blackhole','r/blackhole.jpg',2100,'A black hole with a glowing disc (computed by tracing light rays)',*OWN,dict(q=86)),
('einstein2','img/src2/einstein2.jpg',1600,'Albert Einstein, about 1945 to 1947, photographed by Orren Jack Turner',LOC,P0,l+'92519660/',dict(crop=(.05,.03,.95,.93))),
*[(i,f'img/carol/c{n}.jpg',900,t+', by John Leech, from A Christmas Carol, 1843','Project Gutenberg',P0,'https://www.gutenberg.org/ebooks/46',dict(crop=c)) for i,n,t,c in (('ghost1','04','Scrooge extinguishes the first of the three spirits',(.02,.01,.98,.98)),('ghost2','05','Scrooge’s third visitor',(.03,.01,.97,.90)),('ghost3','07','The last of the spirits',(.03,.01,.97,.90)))],
('clocktower','r/clocktower.jpg',1440,'A tower of clocks (computer render)',*OWN,dict(q=88)),
# Part 5
('splash','r/splash.png',3600,'A splash (computer render)',*OWN,dict(q=86)),
('egg','r/egg.png',1900,'An egg in pieces (computer render)',*OWN,dict(q=88)),
('andromeda','img/src2/andromeda.jpg',2600,'The Andromeda Galaxy in ultraviolet light, GALEX, 2003','NASA / JPL-Caltech',P0,na+'PIA04921',{}),
*[(f'worth{i}',f'img/splash/photo-{f}-f.jpg',1300,'Splash of a drop, from A Study of Splashes by A. M. Worthington, 1908','Project Gutenberg / Internet Archive',P0,'https://www.gutenberg.org/ebooks/39831',dict(crop=(.03,.03,.97,.97))) for i,f in ((1,'p017-05'),(2,'p019-10'),(3,'p021-15'),(4,'p023-19'))],
# Part 6
('chair','r/chair.jpg',3600,'An empty chair on rails (computer render)',*OWN,dict(q=86)),
('party','r/party.png',1800,'A party for time travellers (computer render)',*OWN,dict(q=88)),
('cupola','img/src2/cupola.jpg',2400,'ESA astronaut Sophie Adenot looks at the Earth below from the cupola 2026 JSC','NASA / JSC',P0,'https://images.nasa.gov/details/iss075e0121412',{}),
('krikalev','img/src2/krikalev.jpg',700,'Krikalev in front of flight deck windows 2001 JSC','NASA / JSC',P0,'https://images.nasa.gov/details/s102e5139',{}),
# Part 7
('mayfly', 'img/src2/mayfly.jpg', 1299, 'Five dragonflies and four mayflies. Coloured engraving by J. Newton, ca. 1780, after J. Barbut.', 'Wellcome Collection',P0,'https://wellcomecollection.org/works/k9xecxkk',{}),
('sharks', 'img/src2/sharks.jpg', 1408, 'Above, a lesser spotted shark; middle, a porbeagle; below, a white shark. Coloured engraving by W. H. Lizars.', 'Wellcome Collection',P0,'https://wellcomecollection.org/works/zzk4887y',{}),
('eos', 'img/src2/eos.jpg', 1600, 'Achilles Painter Terracotta Nolan neck-amphora (jar) ca. 470–460 BCE', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/251933',{}),
('nietzsche', 'img/src2/nietzsche.jpg', 1400, 'F. Nietzsche [between ca. 1910 and ca. 1915', 'Library of Congress',P0,'https://www.loc.gov/pictures/item/2014697837/',{}),
('seneca', 'img/src2/seneca.jpg', 1600, 'Seneca preparing his own death in his bath. Engraving by C. Galle, 1615, after P.P. Rubens.', 'Wellcome Collection',P0,'https://wellcomecollection.org/works/m4a4ry6a',{}),
('oldwoman', 'img/src2/oldwoman.jpg', 2000, 'Rembrandt (Rembrandt van Rijn) Old Woman Cutting Her Nails ca. 1655–60', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/437412',{}),
('mother', 'img/src2/mother.jpg', 1686, 'Julius Gari Melchers Mother and Child c. 1906 6761', 'The Art Institute of Chicago',P0,'https://www.artic.edu/artworks/86780',{}),
('deathgent', 'img/src2/deathgent.jpg', 1600, 'Dance of death: death and the gentleman. Etching attributed to J.-A. Chovin, 1720-1776, after the Basel dance of death.', 'Wellcome Collection',P0,'https://wellcomecollection.org/works/khhzdukv',{}),
('ages', 'img/src2/ages.jpg', 2400, 'Gerhard Altzenbach The Eleven Ages of Man 1609–72', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/701308',{}),
('tapestry', 'img/src2/tapestry.jpg', 2600, 'Bernard van Orley The Twelve Ages of a Man: The Second Three Ages (18-36), or Summer ca. 1515', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/227721',{}),
('ship', 'img/src2/ship.jpg', 2400, 'Wenceslaus Hollar Dutch East Indiaman 1647', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/361533',{}),
('snow', 'img/src2/snow.jpg', 2400, 'Utagawa Hiroshige A Snowy Evening at Kanbara Station ca. 1833–34', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/36937',{}),
('jain', 'img/src2/jain.jpg', 2000, 'Jain cosmological map of adhaidvipa 1900', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/711314',{}),
('vishnu', 'img/src2/vishnu.jpg', 1800, 'Vishnu lying on a serpent, with Lakshmi massaging his feet and Brahma in heaven. Chromolithograph.', 'Wellcome Collection',P0,'https://wellcomecollection.org/works/ycr73tez',{}),
('bubbles', 'img/src2/bubbles.jpg', 2400, 'Jean Siméon Chardin Soap Bubbles ca. 1733–34', 'The Metropolitan Museum of Art',P0,'https://www.metmuseum.org/art/collection/search/435888',{}),
('boat','r/boat.png',3600,'A paper boat, folded from a calendar page (computer render)',*OWN,dict(q=86)),
('redgiant','r/redgiant.png',2200,'The Sun as a red giant, with the Earth in front of it (computed picture)',*OWN,dict(q=88)),
('flip601','r/flip601_final.png',3600,'Six o’clock again (computer render)',*OWN,dict(q=86)),
*[(f'wheat{i}',f'img/src2/wheat{i}.jpg',1200,'Claude Monet, '+t+', 1890–91',AIC,CC0,a+n,{}) for i,t,n in((1,'Stacks of Wheat (End of Summer)','64818'),(2,'Stack of Wheat','111318'),(3,'Stacks of Wheat (End of Day, Autumn)','14624'),(4,'Stack of Wheat (Thaw, Sunset)','100191'),(5,'Stacks of Wheat (Sunset, Snow Effect)','81545'),(6,'Stack of Wheat (Snow Effect, Overcast Day)','16560'))],
]
for id,src,wd,t,cr,li,pg,o in T:
    if (ONLY and id not in ONLY) or (not ONLY and id in C and os.path.exists(f'{B}/images/{id}.jpg')): continue
    if not os.path.exists(f'{SRC}/{src}'): print('waiting for',src); continue
    im=Image.open(f'{SRC}/{src}')
    if o.get('bg') is not None and im.mode=='RGBA': b=Image.new('RGB',im.size,o['bg']); b.paste(im,mask=im.split()[3]); im=b
    im=im.convert('RGB')
    if 'crop' in o: W,H=im.size; im=im.crop(tuple(int(x*y) for x,y in zip(o['crop'],(W,H,W,H))))
    if o.get('flip'): im=ImageOps.mirror(im)
    if im.width>wd: im=im.resize((wd,round(im.height*wd/im.width)),Image.LANCZOS)
    im.save(f'{B}/images/{id}.jpg',quality=o.get('q',82),optimize=True,progressive=True)
    C[id]=dict(file=id+'.jpg',title=t,credit=cr,licence=li,source=pg,w=im.width,h=im.height); print(id,im.size,os.path.getsize(f'{B}/images/{id}.jpg')//1000,'kB')
json.dump(C,open(J,'w'),indent=1,ensure_ascii=False)
