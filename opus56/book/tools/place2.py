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
*[(f'wheat{i}',f'img/src2/wheat{i}.jpg',1200,'Claude Monet, '+t+', 1890–91',AIC,CC0,a+n,{}) for i,t,n in((1,'Stacks of Wheat (End of Summer)','64818'),(2,'Stack of Wheat','111318'),(3,'Stacks of Wheat (End of Day, Autumn)','14624'),(4,'Stack of Wheat (Thaw, Sunset)','100191'),(5,'Stacks of Wheat (Sunset, Snow Effect)','81545'),(6,'Stack of Wheat (Snow Effect, Overcast Day)','16560'))],
]
for id,src,wd,t,cr,li,pg,o in T:
    if (ONLY and id not in ONLY) or (not ONLY and id in C and os.path.exists(f'{B}/images/{id}.jpg')): continue
    im=Image.open(f'{SRC}/{src}')
    if o.get('bg') is not None and im.mode=='RGBA': b=Image.new('RGB',im.size,o['bg']); b.paste(im,mask=im.split()[3]); im=b
    im=im.convert('RGB')
    if 'crop' in o: W,H=im.size; im=im.crop(tuple(int(x*y) for x,y in zip(o['crop'],(W,H,W,H))))
    if o.get('flip'): im=ImageOps.mirror(im)
    if im.width>wd: im=im.resize((wd,round(im.height*wd/im.width)),Image.LANCZOS)
    im.save(f'{B}/images/{id}.jpg',quality=o.get('q',82),optimize=True,progressive=True)
    C[id]=dict(file=id+'.jpg',title=t,credit=cr,licence=li,source=pg,w=im.width,h=im.height); print(id,im.size,os.path.getsize(f'{B}/images/{id}.jpg')//1000,'kB')
json.dump(C,open(J,'w'),indent=1,ensure_ascii=False)
