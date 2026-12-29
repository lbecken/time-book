"""light.py : small copies of all pictures in build/light, for the light edition (LIGHT=1 node build.js ...)."""
import glob, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None; os.makedirs('build/light', exist_ok=True)
for f in glob.glob('images/*.*'):
    if not f.endswith(('.jpg', '.png')): continue
    m = Image.open(f); k = min(1, 1400 / max(m.size)); icc = m.info.get('icc_profile'); m = m.resize((round(m.width * k), round(m.height * k)), Image.LANCZOS) if k < 1 else m
    m.save('build/light/' + os.path.basename(f), **({'quality': 72, 'optimize': True} if f.endswith('.jpg') else {'optimize': True}), **({'icc_profile': icc} if icc else {}))
