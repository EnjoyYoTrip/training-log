import sys;sys.path.insert(0,'.')  # needs ecorche.glb from github.com/Charleeh/ecorche; edit its path in load.py
from load import load
import numpy as np,json,base64,fast_simplification as fs
from scipy import ndimage as nd
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
G={'chest':['Clavicular part of left pectoralis major','Sternocostal part of left pectoralis major'],
'fdelt':['Clavicular part of left deltoid'],'sdelt':['Acromial part of left deltoid'],'rdelt':['Spinal part of left deltoid'],
'biceps':['Long head of left biceps brachii','Short head of left biceps brachii','Left brachialis'],
'triceps':['Long head of left triceps brachii','Lateral head of left triceps brachii','Medial head of left triceps brachii','Left anconeus'],
'forearms':['Left brachioradialis','Left extensor carpi radialis longus','Left extensor carpi radialis brevis','Left extensor digitorum','Left extensor digiti minimi','Left extensor carpi ulnaris','Left extensor carpi ulnaris (2)','Left flexor carpi radialis','Left palmaris longus','Left flexor digitorum superficialis','Left flexor digitorum superficialis (2)','Humeral head of left flexor carpi ulnaris','Ulnar head of left flexor carpi ulnaris','Humeral head of left pronator teres','Ulnar head of left pronator teres','Left abductor pollicis longus','Left extensor pollicis brevis'],
'traps':['Descending part of left trapezius','Transverse part of left trapezius'],
'upback':['Ascending part of left trapezius','Left infraspinatus muscle','Left teres minor','Left teres major','Left rhomboid major'],
'lats':['Left latissimus dorsi'],'lowback':['Left posterior layer of thoracolumbar fascia'],
'abs':['Left rectus abdominis'],'obliques':['Left external oblique'],
'glutes':['Left gluteus maximus','Left gluteus medius'],
'quads':['Left rectus femoris','Left vastus lateralis','Left vastus medialis'],
'hams':['Long head of left biceps femoris','Short head of left biceps femoris','Left semitendinosus','Left semimembranosus'],
'adductors':['Left adductor longus','Left adductor magnus','Left gracilis','Left pectineus'],
'calves':['Medial head of left gastrocnemius','Lateral head of left gastrocnemius','Left soleus'],
'':['Left sternocleidomastoid','Left serratus anterior','Left sartorius','Left tensor fasciae latae','Left iliotibial tract','Left tibialis anterior','Left fibularis longus','Left fibularis brevis','Left extensor digitorum longus','Left coracobrachialis','Left calcaneal tendon','Left splenius capitis','Left levator scapulae','Left sternohyoid','Left omohyoid']}
M=load()
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
ARMN=[n for n in M if (M[n]['side']=='left') and any(w in n for w in('deltoid','brachii','brachialis','brachioradialis','anconeus','carpi','palmaris','digitorum superficialis','digitorum profundus','pronator','supinator','left extensor digit','Left extensor digitorum','digiti minimi','pollicis long','pollicis brevis','extensor indicis','coracobrach','humerus','Left radius','Left ulna')) and 'foot' not in n and 'digitorum longus' not in n and 'of left hand' not in n and 'Left abductor pollicis brevis' not in n and 'Left flexor pollicis brevis' not in n]
_b=np.r_[M['Left humerus']['v'],M['Left radius']['v'],M['Left ulna']['v']];_y=np.linspace(_b[:,1].min(),_b[:,1].max(),24)
_ax=np.array([_b[np.abs(_b[:,1]-t)<.02][:,[0,2]].mean(0) for t in _y]);_ax=nd.gaussian_filter1d(_ax,1.5,axis=0)
def bulk(p):
    y=p[:,1];ax=np.interp(y,_y,_ax[:,0]);az=np.interp(y,_y,_ax[:,1]);k=1+.17*sm(.88,1.02,y)-.05*sm(1.3,1.42,y)
    return np.c_[ax+(p[:,0]-ax)*k+.006*sm(1.0,1.3,y),y,az+(p[:,2]-az)*k]
def warp(p,n=None):
    if n in ARMN:p=bulk(p)
    return warp0(p)
def warp0(p):
    """same bones, trained build: flatter waist, broader chest and shoulders, thicker limbs"""
    p=p.copy();s=np.sign(p[:,0]);x,y,z=np.abs(p[:,0]),p[:,1],p[:,2]
    arm=sm(.0,.03,x-(.175+(1.34-y)*.09))*(y<1.46)*(y>.6)
    k=sm(.84,.96,y)*(1-sm(1.12,1.26,y))*(1-arm)            # waist
    z=z-np.maximum(0,z-.045)*k*.42;x=x*(1-.05*k)
    h=sm(1.47,1.56,y);x=x*(1-.07*h);z=z-(z-.0)*.07*h;y=y-np.maximum(0,y-1.5)*.1
    b=sm(1.18,1.32,y)*(1-sm(1.40,1.47,y));x=x*(1+.03*b);z=z+np.maximum(0,z-.03)*.06*b
    return np.c_[x*s,y,z]
def vn(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);o=np.zeros_like(v)
    for i in range(3):np.add.at(o,f[:,i],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-12)
# ---- base body from the union of everything
H=.0025;lo=np.array([-.03,-.02,-.2]);dim=np.ceil((np.array([.52,1.76,.26])-lo)/H).astype(int)
occ=np.zeros(dim,bool)
def splat(v,f):
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];L=np.maximum(np.linalg.norm(b-a,axis=1),np.maximum(np.linalg.norm(c-a,axis=1),np.linalg.norm(c-b,axis=1)))
    n=np.ceil(L/(H*.7)).astype(int).clip(1,60)
    for k in np.unique(n):
        q=n==k;i,j=np.meshgrid(np.arange(k+1),np.arange(k+1));o=i+j<=k;u,w=(i[o]/k)[None,:,None],(j[o]/k)[None,:,None]
        P=(a[q][:,None]*(1-u-w)+b[q][:,None]*u+c[q][:,None]*w).reshape(-1,3)
        I=((P-lo)/H).round().astype(int);I=I[((I>=0)&(I<dim)).all(1)];occ[I[:,0],I[:,1],I[:,2]]=True
for n,m in M.items():splat(warp(m['v'],n),m['f'])
yy=lo[1]+H*np.arange(dim[1])[None,:,None]
def closed(o,r):
    o=np.pad(o,20,mode='edge');o=nd.distance_transform_edt(~o)*H<=r
    lab,_=nd.label(~o);o=lab!=lab[-1,-1,-1] if True else o
    return (nd.distance_transform_edt(o)*H>r)[20:-20,20:-20,20:-20]
A=closed(occ,.009);B=closed(occ,.022);C=closed(occ,.0045)
head=(yy>1.5)
xx=lo[0]+H*np.arange(dim[0])[:,None,None];hr=(yy<.86)&(xx>.2)
vol=np.where(head,B,np.where(hr|(yy<.09),C,A))
sd=(nd.distance_transform_edt(vol)-nd.distance_transform_edt(~vol))*H
s0=nd.gaussian_filter(sd,.8);s1=nd.gaussian_filter(sd,2.);s2=nd.gaussian_filter(sd,5.5)
w=sm(1.47,1.55,yy);s=s1*(1-w)+s2*w
hand=(1-sm(.80,.86,yy))*(xx>.2);foot=1-sm(.06,.13,yy);hf=np.maximum(hand,foot);s=s*(1-hf)+s0*hf
xm=1-sm(.006,.02,xx);off=-.0062*(1-w)*(1-hf)*(1-.8*xm)+.0022*hf+.001*w
bv,bf,_,_=marching_cubes(s+off,0,spacing=(H,H,H));bv=bv+lo;bf=bf[:,::-1]
# keep the biggest piece, half body
import scipy.sparse as sp,scipy.sparse.csgraph as cg
def biggest(v,f):
    g=sp.coo_matrix((np.ones(len(f)*2),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),(len(v),)*2);_,l=cg.connected_components(g,False)
    f=f[l[f[:,0]]==np.bincount(l).argmax()];return compact(v,f)
def compact(v,f):
    u,i=np.unique(f,return_inverse=True);return v[u],i.reshape(-1,3)
bv,bf=biggest(bv,bf);print('base',len(bv),len(bf))
bf=bf[(bv[bf][:,:,0]>-.003).all(1)];bv,bf=compact(bv,bf);bv[:,0]=np.maximum(bv[:,0],0)
def lap(v,f,it,lam=.5):
    e=np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]];e=np.r_[e,e[:,::-1]];A=sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(v),)*2).tocsr();A.data[:]=1;d=np.asarray(A.sum(1)).ravel()
    for i in range(it):
        for l in(lam,-lam*1.04):v=v+l*(A@v/d[:,None]-v)
    return v
parts=[]
def simp(v,f,t):
    if len(f)<=t:return v,f
    v,f=fs.simplify(v.astype(np.float32),f.astype(np.int32),target_count=t,agg=3);return np.asarray(v,float),np.asarray(f)
def sub(v,f):
    e=np.sort(np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]],1);u,i=np.unique(e,axis=0,return_inverse=True);i=i.reshape(3,-1)+len(v)
    return np.r_[v,v[u].mean(1)],np.r_[np.c_[f[:,0],i[0],i[2]],np.c_[f[:,1],i[1],i[0]],np.c_[f[:,2],i[2],i[1]],np.c_[i[0],i[1],i[2]]]
bs=lap(bv,bf,6);v,f=simp(bs,bf,8000);parts.append(('skin',v,f))
BUD={'lats':1500,'abs':2200,'obliques':1800,'chest':1100,'quads':1200,'glutes':900,'lowback':500}
rect=warp(M['Left rectus abdominis']['v'])
for k,ns in G.items():
    for n in ns:
        m=M[n];v=warp(m['v'],n);f=m['f']
        if len(f)<1400:v,f=sub(v,f);v=lap(v,f,5)
        else:v=lap(v,f,4)
        if k=='obliques':   # open the sheath in front of the abs
            ys=np.linspace(.86,1.27,42);bx=np.array([rect[np.abs(rect[:,1]-y)<.012][:,0].max() for y in ys]);bx=nd.gaussian_filter1d(bx,2)
            c=v[f].mean(1);cut=(c[:,2]>.0)&(c[:,0]<np.interp(c[:,1],ys,bx)-.001);f=f[~cut];v,f=compact(v,f)
        if k=='lats':    # leave the lower-back sheet showing
            fa=warp(M['Left posterior layer of thoracolumbar fascia']['v']);c=v[f].mean(1);d,_=cKDTree(fa[:,:2]).query(c[:,:2]);f=f[~((d<.007)&(c[:,2]<0))];v,f=compact(v,f);v,f=biggest(v,f)
        if k=='lowback':v[:,2]-=.0062
        if k=='abs':v[:,2]+=.004
        v,f=simp(v,f,BUD.get(k,700 if k else 500));v,f=compact(v,f);parts.append((k,v,f))
print(sum(len(p[2]) for p in parts),'tris half',sum(len(p[1]) for p in parts),'verts')
np.save('parts.npy',np.array([dict(k=k,v=v,f=f) for k,v,f in parts],dtype=object),allow_pickle=True)
# occlusion: how buried each point is in the smoothed body volume
sdw=nd.gaussian_filter(sd,2.5)
import pickle
def samp(vol,p):return nd.map_coordinates(vol,((p-lo)/H).T,order=1,mode='nearest')
blob=bytearray();head=[]
for k,v,f in parts:
    n=vn(v,f)
    if k=='skin':e=v[:,0]<.0015;n[e,0]=0;n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    ao=np.ones(len(v))
    for d in(.008,.018,.035):ao*=1-np.clip(samp(sd,v+n*d)+d*.9,0,d)/d*.42
    ao=np.clip(ao,0,1)
    q=np.round(v*30000/1.8).astype('<i2');assert len(v)<65536
    N=np.round(n*127).astype('i1');a=np.round(ao*255).astype('u1')
    head.append([k,len(v),len(f)])
    for x in(q.tobytes(),f.astype('<u2').tobytes(),N.tobytes(),a.tobytes()):
        blob+=x
        if len(blob)%2:blob+=b'\0'
open('body.js','w').write('/* Body model adapted from Écorché (github.com/Charleeh/ecorche), CC BY-SA 4.0. See CREDITS.md. */\nexport const parts='+json.dumps(head,separators=(',',':'))+';\nexport const data="'+base64.b64encode(blob).decode()+'";\n')
import os,gzip;print('body.js',os.path.getsize('body.js'),'gz',len(gzip.compress(open('body.js','rb').read())))
