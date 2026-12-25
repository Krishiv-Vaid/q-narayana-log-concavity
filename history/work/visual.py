import pymupdf as fitz
from PIL import Image, ImageChops
doc=fitz.open("work/tex/narayana-paper.pdf")
out=Image.new('RGB',(216*5,280*((len(doc)+4)//5)),"#ccc")
for i,p in enumerate(doc):
    pix=p.get_pixmap(matrix=fitz.Matrix(.34,.34))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    out.paste(im,(i%5*216,i//5*280))
    txt=p.get_text()
    assert '??' not in txt and 'TODO' not in txt
    if i in [0,1,3,18,19,len(doc)-1,len(doc)-2]:
        p.get_pixmap(matrix=fitz.Matrix(1.12,1.12)).save(f"work/print{i+1}.png")
    if not(i%5):print(i+1,txt[:74])
    if 'Table 3.' in txt or 'Figure 1.' in txt: print("Table or figure",i+1)
    for obj in p.get_text('dict')['blocks']:
        for line in obj.get('lines',[]):
            assert all(s['color']==0 for s in line['spans'])
    assert all(l.get("page",1)>=0 for l in p.get_links() if l["kind"]==1)
out.save('work/layout.png')
print("Pages",len(doc),"Links",sum(len(p.get_links()) for p in doc))
