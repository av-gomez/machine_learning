# Integrantes: Amanda Valery Gomez Flores (20212030) y Jhanela Luz Carhuaz Fuster (20205860)
from PIL import Image; import numpy as np, math
Image.MAX_IMAGE_PIXELS=None
R="C:/Users/BYA/Documents/proyecto/datos/recortes/"
T=dict(n=0,h=0,a=0)
for z in ["sandia","carabaya","altomayo"]:
    L={}
    for n in ["jrc_bosque2020","hansen_perdida","alertas_perdida","geobosques_perdida"]:
        im=Image.open(R+f"{z}/{n}.tif"); L[n]=np.array(im)
        if n[0]=="j": sc=im.tag_v2.get(33550); tp=im.tag_v2.get(33922); print(z,"escala",sc,"origen",tp)
        v,c=np.unique(L[n],return_counts=True); print("  ",n,L[n].shape,dict(zip(v.tolist(),c.tolist())))
    b=L["jrc_bosque2020"]==1; h=L["hansen_perdida"]; H=(h>=21)&(h<=25)&b
    g=L["geobosques_perdida"]; G=(g>=21)&(g<=25)&b
    lat=tp[4]; my=sc[1]*111000 if sc[1]<1 else sc[1]; mx=sc[0]*111320*math.cos(math.radians(lat)) if sc[0]<1 else sc[0]
    ky,kx=round(100/my),round(100/mx); ny,nx=b.shape[0]//ky,b.shape[1]//kx
    f=lambda m:m[:ny*ky,:nx*kx].reshape(ny,ky,nx,kx).mean((1,3))
    fb,fh=f(b),f(H); ok=fb>=.5
    print(f"  px {mx:.1f}x{my:.1f} m, celda {kx}x{ky}px; celdas {ny*nx}; con bosque>=50% {ok.sum()}")
    for u in(.1,.25,.5):print("   perdida Hansen >=",u,":",(ok&(fh>=u)).sum(),f"{(ok&(fh>=u)).sum()/ok.sum():.2%}")
    T["n"]+=ok.sum();T["h"]+=(ok&(fh>=.25)).sum();T["a"]+=(ok&(fh>=.1)).sum()
print(T, T["h"]/T["n"],T["a"]/T["n"])
