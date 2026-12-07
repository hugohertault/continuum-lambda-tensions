import sys, json
sys.argv=['x']
src=open('fphi_r.py').read().split("if __name__ == '__main__':")[0]
src=src.replace("def Sprof(kind, zt, w=0.25):","def Sprof(kind, zt, w=None):\n    w = WOFF if w is None else w")
WOFF=0.25
exec(src)
res={}
for w in (0.25,0.5,1.0):
    WOFF=w
    for shoes in (False,True):
        k=f'B_400_w{w}_{"SH0ES" if shoes else "sans"}'; res[k]=fit('B',400,shoes); print(k,{a:round(b,4) for a,b in res[k].items()},flush=True)
json.dump(res,open('fphi_w.json','w'),indent=1)
