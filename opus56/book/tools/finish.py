"""finish.py raw.pdf meta.json out.pdf : metadata, bookmarks, two-page view with the cover alone."""
import sys,json
from pypdf import PdfReader,PdfWriter
from pypdf.generic import NameObject
raw,meta,out=sys.argv[1:4]; m=json.load(open(meta)); w=PdfWriter(clone_from=raw)
for t in m['titles']:
    if t['t']: w.add_outline_item(title=t['t'],page_number=t['i'])
w.add_metadata({'/Title':'TIME: The unstoppable river','/Subject':'What time is, how we measure it, how it feels, and where it goes'})
w.page_layout='/TwoPageRight'; w.page_mode='/UseNone'
w.compress_identical_objects(); w.write(out)
import os; print(out,len(w.pages),'pages',round(os.path.getsize(out)/1e6,1),'MB')
