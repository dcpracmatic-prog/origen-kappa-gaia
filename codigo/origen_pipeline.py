#!/usr/bin/env python3
"""ORIGEN-Gaia: pares, placebo, sintetico y ajuste desde una sola corrida.
Autor: Arturo Salvador Balderas Hernandez
Uso:  python origen_pipeline.py          (Gaia DR3 real, requiere internet)
      python origen_pipeline.py --demo   (autoprueba sin internet; NO son resultados)
Limitaciones declaradas: triples de juguete, masas como en v5, EFE aproximado,
sin correccion de perspectiva."""
import sys, io, json, time, hashlib, urllib.request, urllib.parse
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

G,MS,AU=6.67430e-11,1.98847e30,1.495978707e11
MODELOS={"newton":0,"origen_omega":7.1317e-11,"kappa_g":1.0416e-10,"RAR":1.2e-10}
G_EXT=1.8e-10
BINS_G=[-10.8,-10.2,-9.8,-9.2,-8.5,-7.5]; BINS_V=np.linspace(0,3,31)
DEMO="--demo" in sys.argv

def _tap(q):
    u="https://gea.esac.esa.int/tap-server/tap/sync?"+urllib.parse.urlencode(
        {"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","QUERY":q})
    for i in range(8):
        try: return urllib.request.urlopen(u,timeout=300).read()
        except Exception as e: print("reintento",i,e); time.sleep(20)
    raise RuntimeError("TAP sin respuesta")

def descarga():
    # Verificacion anti-truncado: el TAP sincrono devolvio una vez franjas de
    # 32,769 filas cuando el conteo real era 36,157/35,659 (2026-12-23).
    # Cada franja se descarga solo si su conteo COUNT(*) coincide exacto.
    out=[]
    for ra0 in range(0,360,30):
        donde=("FROM gaiadr3.gaia_source WHERE parallax>6.67 AND parallax_over_error>20 "
               "AND ruwe<1.4 AND phot_g_mean_mag<16 AND (non_single_star=0 OR non_single_star IS NULL) "
               f"AND ra>={ra0} AND ra<{ra0+30}")
        esperado=int(pd.read_csv(io.BytesIO(_tap("SELECT COUNT(*) AS n "+donde)))["n"][0])
        q=("SELECT source_id,ra,dec,parallax,parallax_error,ruwe,pmra,pmdec,pmra_error,pmdec_error,"
           "phot_g_mean_mag,bp_rp "+donde)
        for intento in range(8):
            d=_tap(q); f=pd.read_csv(io.BytesIO(d))
            if len(f)==esperado: break
            print("franja",ra0,"truncada:",len(f),"esperadas",esperado,"reintento",intento)
            time.sleep(20)
        else: raise RuntimeError(f"franja {ra0} no descarga completa")
        print("franja",ra0,len(f),"conteo verificado",hashlib.sha256(d).hexdigest()[:12])
        out.append(f)
    return pd.concat(out).drop_duplicates("source_id")

def demo():
    r=np.random.default_rng(3); n=3000
    base=pd.DataFrame(dict(ra=r.uniform(0,360,n),dec=np.degrees(np.arcsin(r.uniform(-1,1,n))),
        parallax=r.uniform(7,30,n),pmra=r.normal(0,80,n),pmdec=r.normal(0,80,n)))
    c=base.copy(); s=10**r.uniform(2.4,4.3,n)
    c["dec"]=np.clip(c.dec+s*c.parallax/1000/3600,-90,90)
    vn=np.sqrt(G*1.2*MS/(s*AU))/1000; k=c.parallax/4.74047
    c["pmra"]+=r.normal(0,.45,n)*vn*k; c["pmdec"]+=r.normal(0,.45,n)*vn*k
    d=pd.concat([base,c],ignore_index=True); m=len(d)
    d["source_id"]=np.arange(m); d["parallax_error"]=.02; d["ruwe"]=1.0
    d["pmra_error"]=d["pmdec_error"]=.02
    d["bp_rp"]=1.0; d["phot_g_mean_mag"]=r.uniform(4,7,m)+5*np.log10(100/d.parallax)
    return d

def prepara(d):
    d=d.dropna(subset=["ra","dec","parallax","pmra","pmdec","bp_rp","phot_g_mean_mag"]).copy()
    MG=d.phot_g_mean_mag-5*np.log10(100/d.parallax)
    d["mass"]=np.clip(10**(-0.12*(MG-4.83)),0.1,2.0)
    return d[(MG>2)&(MG<12)&(MG<3.5*d.bp_rp+6)].reset_index(drop=True)

def xyz(ra,dec):
    a,b=np.radians(ra),np.radians(dec)
    return np.c_[np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)]

def candidatos(d,ddec=0.0):
    """Vecinos en la esfera: sin problema de cos(dec) ni cruce RA 0/360."""
    P=xyz(d.ra,d.dec); Q=xyz(d.ra,d.dec+ddec)
    ang=np.radians(30000*d.parallax.values*1.15/1000/3600)
    L=cKDTree(Q).query_ball_point(P,2*np.sin(ang/2))
    i=np.repeat(np.arange(len(d)),[len(x) for x in L]); j=np.fromiter((k for x in L for k in x),int,len(i))
    ok=i!=j; i,j=i[ok],j[ok]
    if ddec==0:
        u=np.unique(np.sort(np.c_[i,j],axis=1),axis=0); i,j=u[:,0],u[:,1]
    A={k:d[k].values for k in ["parallax","parallax_error","pmra","pmdec","mass","ruwe","pmra_error","pmdec_error"]}
    plx=(A["parallax"][i]+A["parallax"][j])/2
    th=2*np.arcsin(np.linalg.norm(P[i]-Q[j],axis=1)/2)
    s=np.degrees(th)*3600*1000/plx
    dp=np.abs(A["parallax"][i]-A["parallax"][j])/np.hypot(A["parallax_error"][i],A["parallax_error"][j])
    return i,j,s,plx,dp,A

def pares(d):
    i,j,s,plx,dp,_=candidatos(d)
    v=(s<30000)&(dp<3)
    return np.bincount(np.r_[i[v],j[v]],minlength=len(d))   # companeras por estrella

def selecciona(d,nv,ddec=0.0):
    i,j,s,plx,dp,A=candidatos(d,ddec)
    M=A["mass"][i]+A["mass"][j]; vN=np.sqrt(G*M*MS/(s*AU))/1000
    k=4.74047/plx
    v=np.hypot(A["pmra"][i]-A["pmra"][j],A["pmdec"][i]-A["pmdec"][j])*k
    sig=np.sqrt(sum(A[c][x]**2 for c in ["pmra_error","pmdec_error"] for x in (i,j)))*k/vN
    aislada=(nv[i]==(1 if ddec==0 else 0))&(nv[j]==(1 if ddec==0 else 0))
    ok=(s>200)&(s<30000)&(dp<3)&aislada&(np.maximum(A["ruwe"][i],A["ruwe"][j])<1.15)&(v/vN<3)&(sig<0.10)
    return pd.DataFrame(dict(i=i[ok],j=j[ok],s=s[ok],lg=np.log10(G*M[ok]*MS/(s[ok]*AU)**2),
                             vt=(v/vN)[ok],sig=sig[ok]))

def kepler(n,r):
    a=10**r.uniform(2.0,4.8,n); M=r.uniform(0.4,2.4,n); e=r.beta(1.5,1.2,n)
    an=r.uniform(0,2*np.pi,n); E=an+e*np.sin(an)
    for _ in range(60): E-=np.clip((E-e*np.sin(E)-an)/(1-e*np.cos(E)),-1,1)
    ci=r.uniform(-1,1,n); w=r.uniform(0,2*np.pi,n); q=np.sqrt(1-e*e)
    k=np.sqrt(G*M*MS/(a*AU))/(1-e*np.cos(E))
    pro=lambda X,Y: np.hypot(X*np.cos(w)-Y*np.sin(w),(X*np.sin(w)+Y*np.cos(w))*ci)
    s=pro(a*(np.cos(E)-e),a*q*np.sin(E)); v=pro(-k*np.sin(E),k*q*np.cos(E))
    g=G*M*MS/(s*AU)**2
    return s,g,v/np.sqrt(G*M*MS/(s*AU))

def sintetico(a0,sigs,n=1_500_000,seed=7):
    """Devuelve histogramas de vtilde por bin de gN: (binarias puras, triples)."""
    r=np.random.default_rng(seed); s,g,vt=kepler(n,r)
    if a0:
        ge=np.hypot(g,G_EXT); vt=vt*np.sqrt(1/(1-np.exp(-np.sqrt(ge/a0))))
    sg=r.choice(sigs,n)
    out=[]
    for mult in (np.ones(n),r.uniform(1.2,2.0,n)):
        x=vt*mult
        x=np.hypot(x+r.normal(0,1,n)*sg,r.normal(0,1,n)*sg)
        ok=(s>200)&(s<30000)&(x<3); lg=np.log10(g)
        out.append(np.array([np.histogram(x[ok&(lg>=lo)&(lg<hi)],BINS_V)[0]
                             for lo,hi in zip(BINS_G,BINS_G[1:])],float))
    return out

def ajusta(datos,plantillas,azar,fazar):
    res={}
    H=np.array([np.histogram(datos.vt[(datos.lg>=lo)&(datos.lg<hi)],BINS_V)[0]
                for lo,hi in zip(BINS_G,BINS_G[1:])])
    norm=lambda x:x/np.maximum(x.sum(-1,keepdims=True),1)
    for m,(puras,trip) in plantillas.items():
        mejor=(-np.inf,0)
        for f in np.linspace(0,0.6,121):
            p=(1-fazar[:,None])*norm((1-f)*norm(puras)+f*norm(trip))+fazar[:,None]*azar
            ll=float((H*np.log(p+1e-6)).sum())
            if ll>mejor[0]: mejor=(ll,f)
        res[m]=dict(lnL=mejor[0],f_triples=float(mejor[1]))
    top=max(v["lnL"] for v in res.values())
    for v in res.values(): v["delta_lnL"]=v.pop("lnL")-top
    return res

def exceso(p,nb=1000):
    r=np.random.default_rng(1); c=p.vt[p.lg>-8.5].values; t=p.vt[p.lg<-9.8].values
    if min(len(c),len(t))<5: return None
    b=[np.median(r.choice(t,len(t)))/np.median(r.choice(c,len(c)))-1 for _ in range(nb)]
    return dict(N_ctrl=len(c),N_test=len(t),base=float(np.median(c)),
                exceso=float(np.median(t)/np.median(c)-1),ic95=np.quantile(b,[.025,.975]).tolist())

def main():
    d=prepara(demo() if DEMO else descarga()); nv=pares(d); p=selecciona(d,nv)
    print("estrellas",len(d),"pares",len(p))
    pl=[selecciona(d,nv,x) for x in (-1.0,-0.5,0.5,1.0)]
    falsos=pd.concat(pl)
    # la busqueda placebo es ordenada (i,j') y la real no: se divide entre 2
    fazar=np.array([min(((falsos.lg>=lo)&(falsos.lg<hi)).sum()/len(pl)/2/max(((p.lg>=lo)&(p.lg<hi)).sum(),1),1)
                    for lo,hi in zip(BINS_G,BINS_G[1:])])
    h=np.histogram(falsos.vt,BINS_V)[0].astype(float)
    azar=(h+1)/(h+1).sum()
    n=200_000 if DEMO else 3_000_000
    sigs=p.sig.values
    T={m:sintetico(a,sigs,n) for m,a in MODELOS.items()}
    res=dict(demo=DEMO,estrellas=len(d),pares=len(p),exceso=exceso(p),
             fraccion_azar_por_bin=fazar.tolist(),ajuste=ajusta(p,T,azar,fazar))
    # autoprueba: datos falsos con modelo y f conocidos
    r=np.random.default_rng(11); rec={}
    for m,a in MODELOS.items():
        pu,tr=sintetico(a,sigs,n,seed=99); filas=[]
        for k,(lo,hi) in enumerate(zip(BINS_G,BINS_G[1:])):
            N=int(((p.lg>=lo)&(p.lg<hi)).sum())
            q=.85*pu[k]/pu[k].sum()+.15*tr[k]/tr[k].sum()
            c=r.multinomial(N,q/q.sum())
            filas+=[(float((lo+hi)/2),v) for v in np.repeat((BINS_V[:-1]+BINS_V[1:])/2,c)]
        f=ajusta(pd.DataFrame(filas,columns=["lg","vt"]),T,azar,np.zeros(len(fazar)))
        rec[m]=dict(recuperado=max(f,key=lambda x:f[x]["delta_lnL"]),detalle=f)
    res["recuperacion_f015"]=rec
    pre="DEMO_" if DEMO else ""
    p.to_csv(pre+"pares.csv",index=False)
    x,y,e=[],[],[]
    ed=np.linspace(-10.8,-8,11)
    for lo,hi in zip(ed,ed[1:]):
        v=p.vt[(p.lg>=lo)&(p.lg<hi)].values
        if len(v)<5: continue
        b=[np.median(r.choice(v,len(v))) for _ in range(1000)]
        m=np.median(v); x.append((lo+hi)/2); y.append(m)
        e.append([m-np.quantile(b,.025),np.quantile(b,.975)-m])
    plt.errorbar(x,y,yerr=np.array(e).T,fmt="o-"); plt.xlabel("log10 gN"); plt.ylabel("mediana v_tilde")
    plt.title("DEMO - datos simulados" if DEMO else "Gaia DR3"); plt.savefig(pre+"vtilde.png",dpi=150)
    res["bins"]=[dict(lg=float(a),mediana=float(b)) for a,b in zip(x,y)]
    res["sha256_pares"]=hashlib.sha256(open(pre+"pares.csv","rb").read()).hexdigest()
    json.dump(res,open(pre+"resultados.json","w"),indent=2)
    print(json.dumps({k:res[k] for k in ["exceso","fraccion_azar_por_bin","ajuste"]},indent=2))
    print("recuperacion:",{m:v["recuperado"] for m,v in rec.items()})

if __name__=="__main__": main()
