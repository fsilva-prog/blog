import re,sys,subprocess,json
src,out,sil_s,txt=sys.argv[1],sys.argv[2],sys.argv[3],open(sys.argv[4]).read().strip()
v=[float(x) for x in sil_s.split()]
sil=list(zip(v[0::2],v[1::2]))
start=max(0,sil[0][1]-0.2); end=min(sil[-1][0]+0.2, sil[-1][1])
speech=[];prev=sil[0][1]
for s,e in sil[1:]:
    speech.append((prev,s));prev=e
total=sum(b-a for a,b in speech)
def at(x):
    for a,b in speech:
        if x<=b-a: return a+x
        x-=b-a
    return speech[-1][1]
chunks=[];cur=[]
for w in txt.split():
    cur.append(w)
    if len(cur)>=6 or (re.search(r"[.,:]$",w) and len(cur)>=3): chunks.append(" ".join(cur));cur=[]
if cur: chunks.append(" ".join(cur))
L=sum(len(c)+1 for c in chunks);pos=0
def ts(t):
    t=max(0,t-start);return f"0:{int(t//60):02d}:{t%60:05.2f}"
o=["[Script Info]","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]","Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, BorderStyle, Outline, Shadow","Style: S,Inter Display,64,&H00FFFFFF,&H00000000,&H96000000,1,2,90,90,380,3,14,0","","[Events]","Format: Layer, Start, End, Style, Text"]
for c in chunks:
    a=at(total*pos/L);pos+=len(c)+1;b=at(total*pos/L)
    o.append(f"Dialogue: 0,{ts(a)},{ts(b)},S,{c.rstrip(',.:')}")
open(out+".ass","w").write("\n".join(o))
vf="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,ass="+out+".ass"
subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(start),"-to",str(end),"-i",src,"-map","0:v:0","-map","0:a:0","-vf",vf,"-c:v","libx264","-preset","veryfast","-crf","23","-c:a","aac","-b:a","160k","-movflags","+faststart",out+".tmp.mp4"],check=True)
import os;os.rename(out+".tmp.mp4",out+".mp4");print(out,round(end-start,1))
