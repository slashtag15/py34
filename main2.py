import pygame as pyg
pyg.init()
W=800
H=700
scr=pyg.display.set_mode((W,H))
pyg.display.set_caption("new game")
org="#FF6D00"
blu="#000FFF"
col=["#000FFF","#000000","#ffffff","#FF9496","#FFF000","#F00000"]
ci=0
cc=col[ci]
cct=1000
n="&"
FPS=60
X=400
Y=350
don=False
FPS=60
clc=pyg.time.Clock()
lct=pyg.time.get_ticks()
while not don:
    clc.tick(FPS)
    for ev in pyg.event.get():
        if ev.type==pyg.QUIT:
            pyg.quit()
    key=pyg.key.get_pressed()
    if key[pyg.K_w]:
        Y=Y-5
    if key[pyg.K_s]:
        Y=Y+5
    if key[pyg.K_d]:
        X=X+5
    if key[pyg.K_a]:
        X=X-5
    ct=pyg.time.get_ticks()
    if ct-lct>=cct:
        ci=(ci+1)%len(col)
        cc=col[ci]
        lct=ct
    scr.fill(org)
    pyg.draw.rect(scr,blu,(X,Y,50,50))
    pyg.display.flip()