from PIL import Image,ImageChops
from pathlib import Path
import pdfplumber
with pdfplumber.open('../../winkler-pairs/winkler-pairs.pdf') as f:
 assert f.metadata['Author']==Path('author').read_text().strip()
 assert len(f.pages)==9
 print(f.metadata['Title'])
 for i,p in enumerate(f.pages,1):
  assert p.extract_text(x_tolerance=1).count(f.metadata['Author'])>=1
  assert all(c['non_stroking_color'] in [None,0,(0,0,0),(0.,)] for c in p.chars)
  if i==1:
   assert 'University of Waterloo' in p.extract_text(x_tolerance=1)
  assert 'Mathematical Physics' not in p.extract_text(x_tolerance=1)
img=Image.new('RGB',(391*3,505*3),'#ddd')
for i in range(1,10):
 p=Image.open(f'p-{i}.png').convert('RGB')
 assert not ImageChops.difference(p,p.convert('L').convert('RGB')).getbbox()
 p.thumbnail((385,499))
 img.paste(p,((i-1)%3*391,(i-1)//3*505))
img.save('all.png')
