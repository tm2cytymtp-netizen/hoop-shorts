"""Vinyl-toy athlete: smooth SDF parts -> marching cubes -> skinned to a Mixamo-named T-pose skeleton."""
import numpy as np, json
from skimage import measure
J=dict(Hips=(0,.92,0),Spine=(0,1.02,0),Spine1=(0,1.16,0),Spine2=(0,1.32,0),Neck=(0,1.55,0),Head=(0,1.63,0))
PAR=dict(Hips=None,Spine='Hips',Spine1='Spine',Spine2='Spine1',Neck='Spine2',Head='Neck')
for S,s in(('Left',1),('Right',-1)):
    J.update({S+'Shoulder':(.08*s,1.49,0),S+'Arm':(.265*s,1.47,0),S+'ForeArm':(.58*s,1.47,0),S+'Hand':(.89*s,1.47,0),S+'HandMiddle1':(1.0*s,1.47,0),S+'HandMiddle2':(1.07*s,1.47,0),S+'HandThumb1':(.93*s,1.46,.05),
      S+'UpLeg':(.13*s,.9,0),S+'Leg':(.135*s,.5,0),S+'Foot':(.135*s,.1,-.01),S+'ToeBase':(.135*s,.035,.13)})
    PAR.update({S+'Shoulder':'Spine2',S+'Arm':S+'Shoulder',S+'ForeArm':S+'Arm',S+'Hand':S+'ForeArm',S+'HandMiddle1':S+'Hand',S+'HandMiddle2':S+'HandMiddle1',S+'HandThumb1':S+'Hand',S+'UpLeg':'Hips',S+'Leg':S+'UpLeg',S+'Foot':S+'Leg',S+'ToeBase':S+'Foot'})
names=list(J); idx={n:i for i,n in enumerate(names)}
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,ra,rb,n=2.6,flat=(1,1,1)):
    a,b=np.array(a,float),np.array(b,float); d=b-a; t=np.clip(((P-a)@d)/(d@d),0,1); q=np.abs(P-(a+t[...,None]*d))/np.array(flat)
    return (q**n).sum(-1)**(1/n)-(ra+(rb-ra)*t)
def rbox(P,c,h,r): q=np.abs(P-np.array(c))-np.array(h)+r; return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
from scipy.interpolate import PchipInterpolator as PC
TY=[.7,.82,.95,1.08,1.3,1.44,1.53,1.62]
TW=PC(TY,[.205,.202,.196,.186,.226,.243,.19,.09]);TD=PC(TY,[.138,.136,.131,.126,.146,.14,.115,.08])
def torso(P,grow=0,y0=.86,y1=1.555):
    x,y,z=np.abs(P[...,0]),P[...,1],P[...,2]
    w=TW(np.clip(y,.7,1.62))+grow; d=TD(np.clip(y,.7,1.62))+grow
    e=((x/w)**3+(np.abs(z)/d)**3)**(1/3); s=(e-1)*np.minimum(w,d)
    return np.maximum(s,np.maximum(y0-y,y-y1))
def F_skin(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); v=cap(P,(0,1.42,0),(0,1.68,0),.085,.08)
    a=smin(cap(Q,(.25,1.47,0),(.42,1.47,0),.088,.082),cap(Q,(.42,1.47,0),(.58,1.47,0),.08,.064),.04)
    a=smin(a,smin(cap(Q,(.58,1.47,0),(.68,1.47,0),.066,.072),cap(Q,(.68,1.47,0),(.89,1.47,0),.07,.048),.03),.03)
    h=cap(Q,(.92,1.47,0),(.98,1.47,0),.06,.062,3,(1,.62,1.05)); a=smin(a,h,.03)
    for i,z in enumerate((-.048,-.016,.016,.048)): a=smin(a,cap(Q,(.98,1.47,z),(1.075+(.018 if i in(1,2) else 0),1.47,z*1.08),.0185,.0165,2),.012)
    a=smin(a,cap(Q,(.92,1.462,.05),(1.0,1.45,.098),.024,.019,2),.02)
    l=smin(cap(Q,(.13,.86,0),(.135,.52,0),.105,.075),cap(Q,(.135,.5,0),(.137,.38,-.012),.074,.082),.04); l=smin(l,cap(Q,(.137,.36,-.012),(.135,.1,-.01),.08,.048),.05)
    l=np.maximum(l,P[...,1]-.72); return smin(smin(v,a,.03),l,.01)
def F_sock(P): Q=P.copy();Q[...,0]=np.abs(Q[...,0]); return np.maximum(cap(Q,(.137,.36,-.012),(.135,.06,-.01),.088,.06),np.maximum(P[...,1]-.27,.02-P[...,1]))
def F_shoe(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0])
    s=smin(cap(Q,(.135,.075,-.05),(.138,.062,.15),.072,.066,3,(1,1,1)),cap(Q,(.135,.09,-.03),(.135,.165,-.015),.073,.066),.06)
    return np.maximum(s,.022-P[...,1])
def F_sole(P): Q=P.copy();Q[...,0]=np.abs(Q[...,0]); return np.maximum(cap(Q,(.135,.02,-.052),(.139,.02,.155),.082,.075,2.6),np.abs(P[...,1]-.017)-.019)
def F_jersey(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); t=smin(torso(P,.014,.84),cap(Q,(.0,1.5,0),(.2,1.5,0),.09,.085),.03)
    t=np.maximum(t,-(np.linalg.norm((Q-np.array([.315,1.45,0]))/np.array([.8,1.25,1]),axis=-1)-.098)); neck=np.linalg.norm((P-np.array([0,1.64,.05]))/np.array([1,1.35,1.3]),axis=-1)-.115
    return np.maximum(np.maximum(t,-neck),.845-P[...,1])
def F_tee(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); t=smin(torso(P,.022+.036*ss(1.12,.82,P[...,1]),.8),cap(Q,(0,1.49,0),(.22,1.48,0),.098,.1),.04)
    t=smin(t,np.maximum(cap(Q,(.22,1.475,0),(.5,1.47,0),.108,.118),Q[...,0]-.455),.03); neck=np.linalg.norm(P-np.array([0,1.65,.02]),axis=-1)-.115
    return np.maximum(np.maximum(t,-neck),.8-P[...,1])
def F_jacket(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); y=P[...,1]; puff=.008*np.cos(y*2*np.pi/.095); t=smin(torso(P,.046,.78)-puff,cap(Q,(0,1.49,0),(.22,1.48,0),.12,.12),.05)
    t=smin(t,cap(Q,(.22,1.475,0),(.58,1.47,0),.125,.104)-.007*np.cos(Q[...,0]*2*np.pi/.09),.04); t=smin(t,cap(Q,(.58,1.47,0),(.86,1.47,0),.104,.078)-.007*np.cos(Q[...,0]*2*np.pi/.09),.03)
    col=np.maximum(np.abs(np.linalg.norm((P-np.array([0,1.6,.0]))[...,[0,2]],axis=-1)-.135)-.028,np.abs(y-1.6)-.055); t=smin(t,col,.04)
    return np.maximum(t,-(np.linalg.norm((P-np.array([0,1.68,0])),axis=-1)-.105))
def F_blazer(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); y=P[...,1]; t=smin(torso(P,.03+.02*ss(1.05,.8,y),.76),cap(Q,(0,1.49,0),(.22,1.485,0),.112,.112),.045)
    t=smin(t,cap(Q,(.22,1.475,0),(.58,1.47,0),.112,.094),.035); t=smin(t,cap(Q,(.58,1.47,0),(.88,1.47,0),.094,.08),.025); neck=np.linalg.norm(P-np.array([0,1.66,.02]),axis=-1)-.112
    return np.maximum(np.maximum(t,-neck),.77-y)
def legs(P,g,y0,flare):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]); y=P[...,1]; k=np.clip((.86-y)/(.86-y0),0,1); r=.112+g+flare*k
    q=np.abs(Q-np.stack([np.full_like(y,.128)+(.034 if flare>0 else .012)*k,y,0*y],-1)); l=(q[...,0]**3+q[...,2]**3)**(1/3)-r; l=np.maximum(l,np.maximum(y0-y,y-.88))
    return smin(l,torso(P,.012+g*1.9,.845,1.0),.085)
def F_shorts(P): return np.maximum(legs(P,.012,.5,.018),np.maximum(.5-P[...,1],P[...,1]-.97))
def F_pants(P): return np.maximum(legs(P,.004,.09,-.022)-.006*np.sin(P[...,1]*42)*ss(.45,.15,P[...,1]),P[...,1]-.87)
def weights(V,part):
    n=len(V); W=np.zeros((n,len(names))); x=np.abs(V[:,0]); y,z=V[:,1],V[:,2]; L=V[:,0]>=0
    side=lambda nm:(idx['Left'+nm],idx['Right'+nm])
    def add(nm,w):
        if nm in idx: W[:,idx[nm]]+=w
        else: a,b=side(nm); W[:,a]+=np.where(L,w,0); W[:,b]+=np.where(L,0,w)
    arm=ss(.17,.31,x)*ss(1.24,1.36,y); leg=(1-ss(.8,.98,y))*(1-arm)
    if part in('shorts','pants'): leg=(1-ss(.74,.95,y))
    if part in('jersey','tee','jacket','blazer'): leg=(1-ss(.72,.95,y))*.45*(1-arm)
    tor=1-arm-leg; tor=np.clip(tor,0,1)
    # centre blend between legs at the crotch so the fabric does not tear
    c=ss(.0,.09,x); add('UpLeg',0*x)
    k1=ss(.52,.64,x);k2=ss(.85,.93,x);k3=ss(.975,1.02,x);k4=ss(1.045,1.09,x); th=(part=='skin')*ss(.055,.075,z)*ss(.92,.96,x)
    add('Shoulder',arm*(1-ss(.2,.3,x))*.6); add('Arm',arm*((1-k1)-(1-ss(.2,.3,x))*.6)); add('ForeArm',arm*(k1-k2)); add('Hand',arm*(k2-k3)*(1-th)); add('HandMiddle1',arm*(k3-k4)*(1-th)); add('HandMiddle2',arm*k4*(1-th)); add('HandThumb1',arm*k2*th)
    kn=1-ss(.43,.57,y); an=1-ss(.09,.17,y); toe=ss(.08,.16,z)*an
    if part in('shoe','sole'): kn=np.ones(n); an=1-ss(.13,.2,y)*.5; toe=ss(.07,.15,z)
    u=leg*(1-kn); add('UpLeg',u*(.5+.5*c)); a,b=side('UpLeg'); W[:,a]+=np.where(L,0,u*(.5-.5*c)); W[:,b]+=np.where(L,u*(.5-.5*c),0)
    add('Leg',leg*(kn-an)); add('Foot',leg*(an-toe)); add('ToeBase',leg*toe)
    ys=[.92,1.02,1.16,1.32]; s1=ss(.95,1.09,y);s2=ss(1.09,1.24,y);s3=ss(1.24,1.4,y);s4=ss(1.55,1.62,y) if part=='skin' else 0*y
    add('Hips',tor*(1-s1)); add('Spine',tor*(s1-s2)); add('Spine1',tor*(s2-s3)); add('Spine2',tor*(s3-s4)); add('Neck',tor*s4)
    W=np.clip(W,0,None); o=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,o,1); w/=w.sum(1,keepdims=True)+1e-9; return o,w
buf=bytearray(); meta={'joints':[{'name':n,'pos':J[n],'parent':PAR[n]} for n in names],'parts':{}}
def put(a): 
    while len(buf)%4: buf.append(0)
    o=len(buf); buf.extend(a.tobytes()); return [o,a.size]
B={'skin':(F_skin,(-1.15,.0,-.16),(1.15,1.74,.16),.0165),'sock':(F_sock,(-.28,.0,-.16),(.28,.32,.2),.015),'shoe':(F_shoe,(-.26,.0,-.18),(.26,.27,.26),.015),'sole':(F_sole,(-.26,-.02,-.18),(.26,.06,.27),.0125),
 'jersey':(F_jersey,(-.36,.8,-.24),(.36,1.68,.24),.0125),'tee':(F_tee,(-.52,.76,-.24),(.52,1.68,.24),.0135),'jacket':(F_jacket,(-.98,.72,-.26),(.98,1.72,.26),.017),'blazer':(F_blazer,(-.99,.74,-.26),(.99,1.7,.26),.0165),'shorts':(F_shorts,(-.36,.46,-.25),(.36,1.03,.25),.0125),'pants':(F_pants,(-.34,.05,-.22),(.34,1.03,.22),.019)}
for k,(f,lo,hi,h) in B.items():
    ax=[np.arange(lo[i],hi[i]+h,h) for i in range(3)]; G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); s=f(G); s[[0,-1]]=1;s[:,[0,-1]]=1;s[:,:,[0,-1]]=1
    V,T,N,_=measure.marching_cubes(s,0,spacing=(h,)*3); V+=np.array(lo); e=2e-3
    N=np.stack([f(V+e*np.eye(3)[i])-f(V-e*np.eye(3)[i]) for i in range(3)],-1); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
    # winding check
    fn=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); 
    if (fn*N[T[:,0]]).sum()<0: T=T[:,::-1]
    o,w=weights(V,k); meta['parts'][k]={'pos':put(V.astype('f4')),'nor':put(N.astype('f4')),'idx':put(T.astype('u4').copy()),'si':put(o.astype('u2')),'sw':put(w.astype('f4'))}; print(k,len(V),len(T))
open('../toy/toy.bin','wb').write(buf); json.dump(meta,open('../toy/toy.json','w'))
