"""Outline a word with a chosen Archivo width/weight per letter -> JSON of SVG paths (units: 1000/em, y down)."""
import sys,json
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont as inst
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
src,out=sys.argv[1:3]; o={}
for spec in sys.argv[3:]:
    ch,wd,wt=spec.split(','); f=inst(TTFont(src),dict(wdth=float(wd),wght=float(wt))); gs=f.getGlyphSet(); g=gs[f.getBestCmap()[ord(ch)]]; b=BoundsPen(gs); g.draw(b); x0,y0,x1,y1=b.bounds
    p=SVGPathPen(gs,lambda v:f'{v:.1f}'); g.draw(TransformPen(p,(1,0,0,-1,-x0,y1))); o[spec]=dict(d=p.getCommands(),w=x1-x0,h=y1-y0)
json.dump(o,open(out,'w')); print({k:(round(v['w']),round(v['h'])) for k,v in o.items()})
