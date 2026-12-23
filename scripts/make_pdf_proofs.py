"""Create compact page-layout proof sheets from rendered Poppler previews."""
import sys
from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
root=Path(sys.argv[1])
for kind in ["main","Supplement-A","Supplement-B"]:
    pages=sorted(root.glob("Buhler-PT3.51-"+kind+"-*.png"))
    if not pages:raise SystemExit("No pages for "+kind)
    for i in range(0,len(pages),4):
        batch=pages[i:i+4]
        sheet=Image.new("RGB",(1420,1840),"#e6ebef")
        d=ImageDraw.Draw(sheet)
        for n,p in enumerate(batch):
            im=Image.open(p).convert("RGB")
            im.thumbnail((690,870))
            x=10+(n%2)*705;y=25+(n//2)*905
            sheet.paste(im,(x+(690-im.width)//2,y))
            d.text((x+5,y-16),p.stem,fill="#172d3e")
        sheet.save(root/f"proof-{kind}-{i//4+1:02d}.jpg",quality=70,optimize=True)
