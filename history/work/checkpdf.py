import pymupdf as f
from PIL import Image
d=f.open("work/tex/narayana-revised.pdf")
im=Image.new('RGB',(5*214,((len(d)+4)//5)*278),'#aaa')
for n,p in enumerate(d):
    words=[a[4] for a in p.get_text('words') if 60<a[1]<735]
    print(n+1,' '.join(words[:4]),' ... ',' '.join(words[-4:]))
    assert '??' not in p.get_text()
    pix=p.get_pixmap(matrix=f.Matrix(.34,.34))
    im.paste(Image.frombytes('RGB',(pix.width,pix.height),pix.samples),(214*(n%5),278*(n//5)))
    if n in [0,2,12,13]:p.get_pixmap().save('work/p%d.png'%(n+1))
im.save('work/pages.png')
