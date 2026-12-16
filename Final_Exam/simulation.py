"""Reproduce the seed-42 example and Monte Carlo sensitivity experiments. Synthetic only."""
from pathlib import Path
import json, hashlib, platform
import numpy as np
import pandas as pd
from scipy import stats
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent/'simulation'
X='daily_video_hours'; Y='simulated_procrastination_score'; N=120; SEED=42; B=2000; R=2000
COLS=['student_id',X,'during_study','study_year',Y,'data_type']

def generate(seed=SEED,n=N,positive=True):
    rng=np.random.default_rng(seed)
    x=np.clip(rng.lognormal(.35,.7,n),0,8)
    d=rng.binomial(1,1/(1+np.exp(-(-1.2+.45*x))),n)
    y=np.clip(2.5+(0.24*x+0.35*d if positive else 0)+rng.normal(0,.65,n),1,5)
    return pd.DataFrame(dict(student_id=[f'S{i:03d}' for i in range(1,n+1)],daily_video_hours=np.round(x,2),during_study=np.where(d==1,'Yes','No'),study_year=rng.choice([1,2,3,4],n),simulated_procrastination_score=np.round(y,2),data_type='synthetic_simulation'))

def clean(raw):
    if not set(COLS)<=set(raw.columns): raise ValueError('Required columns missing')
    d=raw.copy(); d[X]=pd.to_numeric(d[X],errors='coerce'); d[Y]=pd.to_numeric(d[Y],errors='coerce'); d['study_year']=pd.to_numeric(d['study_year'],errors='coerce')
    valid=d.student_id.notna() & d.student_id.astype(str).str.strip().ne('') & d[X].between(0,8) & d[Y].between(1,5) & d.during_study.isin(['Yes','No']) & d.study_year.isin([1,2,3,4]) & d.data_type.eq('synthetic_simulation')
    v=d.loc[valid].copy(); out=v.drop_duplicates('student_id',keep='first').copy(); out['group']=pd.cut(out[X],[-np.inf,1,3,np.inf],labels=['Baseline','Middle','Heavy'])
    return out,dict(loaded=len(raw),invalid=int((~valid).sum()),duplicates=len(v)-len(out),retained=len(out))

def contrasts(x,y):
    r,p=stats.pearsonr(x,y); z=np.arctanh(r); ci=np.tanh(z+np.array([-1,1])*stats.norm.ppf(.975)/np.sqrt(len(x)-3)); a=y[x>3]; b=y[x<=1]
    if min(len(a),len(b))<2: return dict(r=r,r_p=p,r_lo=ci[0],r_hi=ci[1],heavy_n=len(a),baseline_n=len(b),delta=np.nan,t=np.nan,df=np.nan,welch_p=np.nan,delta_lo=np.nan,delta_hi=np.nan)
    va=a.var(ddof=1)/len(a); vb=b.var(ddof=1)/len(b); se=np.sqrt(va+vb); df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1)); delta=a.mean()-b.mean(); t=delta/se; w=stats.t.ppf(.975,df)*se
    return dict(r=r,r_p=p,r_lo=ci[0],r_hi=ci[1],heavy_n=len(a),baseline_n=len(b),delta=delta,t=t,df=df,welch_p=2*stats.t.sf(abs(t),df),delta_lo=delta-w,delta_hi=delta+w)

def monte_carlo():
    rows=[]
    # Independent streams; matched positive/null runs for efficient comparisons.
    seeds=np.random.SeedSequence(2026).spawn(R)
    for i,s in enumerate(seeds):
        rng=np.random.default_rng(s); x=np.clip(rng.lognormal(.35,.7,N),0,8); d=rng.binomial(1,1/(1+np.exp(-(-1.2+.45*x))),N); e=rng.normal(0,.65,N)
        for scenario,y in [('Positive',2.5+.24*x+.35*d+e),('Null',2.5+e)]:
            rows.append(dict(rep=i,scenario=scenario,**contrasts(np.round(x,2),np.round(np.clip(y,1,5),2))))
    mc=pd.DataFrame(rows); mc.to_csv(ROOT/'results/monte_carlo.csv',index=False)
    summary=[]
    for name,g in mc.groupby('scenario',sort=False):
        w=g.dropna(subset=['welch_p']); row=dict(scenario=name,r_mean=g.r.mean(),r_q025=g.r.quantile(.025),r_q975=g.r.quantile(.975),delta_mean=w.delta.mean(),delta_q025=w.delta.quantile(.025),delta_q975=w.delta.quantile(.975),heavy_mean=g.heavy_n.mean(),heavy_q025=g.heavy_n.quantile(.025),heavy_q975=g.heavy_n.quantile(.975),heavy_le7=(g.heavy_n<=7).mean(),pearson_reject=(g.r_p<.05).mean(),welch_reject=(w.welch_p<.05).mean(),welch_valid=len(w),pearson_n=len(g))
        for test,p,k in [('pearson',row['pearson_reject'],len(g)),('welch',row['welch_reject'],len(w))]: row[test+'_mc_se']=np.sqrt(p*(1-p)/k)
        summary.append(row)
    pd.DataFrame(summary).to_csv(ROOT/'results/monte_carlo_summary.csv',index=False)
    return mc,summary

def figures(x,y,g,groups,mc):
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':160})
    def save(fig,name):
        fig.tight_layout(); fig.savefig(ROOT/f'figures/{name}.png',dpi=250,bbox_inches='tight'); fig.savefig(ROOT/f'figures/{name}.pdf',bbox_inches='tight'); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8.4,1.65)); ax.axis('off'); labels=['Generate\n120 records','Validate\n& group','Estimate\nr, difference, CI','Repeat\npositive / null'];
    for i,l in enumerate(labels):
        px=.12+i*.25; ax.text(px,.5,l,ha='center',va='center',bbox=dict(boxstyle='round,pad=.55',fc='#e8f1f7',ec='#286786'),transform=ax.transAxes)
        if i<3: ax.annotate('',xy=(px+.16,.5),xytext=(px+.10,.5),xycoords='axes fraction',arrowprops=dict(arrowstyle='->',color='#286786'))
    save(fig,'workflow')
    fig,ax=plt.subplots(figsize=(5.4,3.0)); grid=np.linspace(x.min(),x.max(),100); rng=np.random.default_rng(42); idx=rng.integers(0,len(x),(B,len(x))); lines=np.array([np.polyval(np.polyfit(x[i],y[i],1),grid) for i in idx if np.ptp(x[i])>0]); lo,hi=np.quantile(lines,[.025,.975],axis=0); ax.scatter(x,y,s=18,alpha=.58,color='#286786'); ax.plot(grid,np.polyval(np.polyfit(x,y,1),grid),c='#152e44'); ax.fill_between(grid,lo,hi,alpha=.23,color='#286786'); ax.set(xlabel='Viewing hours/day',ylabel='Generated score (1–5)',ylim=(.9,5.1)); save(fig,'scatter')
    fig,ax=plt.subplots(figsize=(5.4,3.0)); vals=[y[g==name] for name in ['Baseline','Middle','Heavy']]; ax.boxplot(vals,tick_labels=[f'{r["group"]}\n(n={r["n"]})' for r in groups],patch_artist=True,boxprops=dict(facecolor='#d4e5ee')); means=np.array([r['mean'] for r in groups]); ax.errorbar([1,2,3],means,yerr=[means-[r['lo'] for r in groups],[r['hi'] for r in groups]-means],fmt='D',c='#b8512e',capsize=4); ax.set(ylabel='Generated score (1–5)',ylim=(.9,5.1)); save(fig,'groups')
    plt.rcParams.update({'font.size':12})
    fig,axs=plt.subplots(1,2,figsize=(6.4,3.1));
    for name,color in [('Positive','#286786'),('Null','#b8512e')]:
        v=mc[mc.scenario==name]; axs[0].hist(v.r,bins=np.linspace(-.4,.8,41),density=True,histtype='step',lw=1.8,label=name,color=color); axs[1].hist(v.delta.dropna(),bins=np.linspace(-1,2,41),density=True,histtype='step',lw=1.8,label=name,color=color)
    for ax,label in zip(axs,['Pearson r','Difference (points)']): ax.axvline(0,color='gray',ls='--',lw=.8); ax.set(xlabel=label,ylabel='Density'); ax.legend(frameon=False,fontsize=10)
    save(fig,'robustness')

def main():
    for p in ['data','results','figures']: (ROOT/p).mkdir(parents=True,exist_ok=True)
    raw=generate(); raw.to_csv(ROOT/'data/seed42_synthetic.csv',index=False); d,audit=clean(raw); d.to_csv(ROOT/'data/seed42_clean.csv',index=False); x=d[X].to_numpy(); y=d[Y].to_numpy(); g=d.group.astype(str).to_numpy(); rng=np.random.default_rng(42); groups=[]
    for name in ['Baseline','Middle','Heavy']:
        a=y[g==name]; ci=np.quantile(rng.choice(a,(B,len(a)),replace=True).mean(axis=1),[.025,.975]); groups.append(dict(group=name,n=len(a),mean=a.mean(),median=np.median(a),sd=a.std(ddof=1),lo=ci[0],hi=ci[1]))
    pd.DataFrame(groups).to_csv(ROOT/'results/group_summary.csv',index=False)
    m=contrasts(x,y); m['spearman_r'],m['spearman_p']=stats.spearmanr(x,y); keep=np.arange(len(x))!=np.argmax(x); m['r_without_max_x']=stats.pearsonr(x[keep],y[keep]).statistic; m['max_x']=x.max(); m['score_at_bounds']=int(((y==1)|(y==5)).sum())
    A=np.column_stack([np.ones(len(x)),x]); Q=np.column_stack([A,x*x]); resid=y-A@np.linalg.lstsq(A,y,rcond=None)[0]; e2=y-Q@np.linalg.lstsq(Q,y,rcond=None)[0]; sse=resid@resid; sse2=e2@e2; m['quadratic_p']=stats.f.sf((sse-sse2)/(sse2/(len(x)-3)),1,len(x)-3); h=np.sum(A*(A@np.linalg.inv(A.T@A)),axis=1); cooks=resid**2/(2*sse/(len(x)-2))*h/(1-h)**2; m['max_cook']=cooks.max(); m['r_without_max_cook']=stats.pearsonr(np.delete(x,np.argmax(cooks)),np.delete(y,np.argmax(cooks))).statistic
    m['heavy_probability']=stats.lognorm.sf(3.005,s=.7,scale=np.exp(.35)); m['prob_heavy_le7']=stats.binom.cdf(7,N,m['heavy_probability']); m['audit']=audit
    mc,summary=monte_carlo(); figures(x,y,g,groups,mc)
    def enc(o): return o.item() if isinstance(o,np.generic) else str(o)
    (ROOT/'results/metrics.json').write_text(json.dumps(m,indent=2,default=enc)+'\n'); (ROOT/'results/environment.txt').write_text(f'Python {platform.python_version()}\nnumpy {np.__version__}\npandas {pd.__version__}\nscipy {scipy.__version__}\nmatplotlib {matplotlib.__version__}\n')
    files=sorted([* (ROOT/'data').glob('*.csv'),*(ROOT/'results').glob('*.csv'),ROOT/'results/metrics.json']); (ROOT/'results/SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT).as_posix()}\n' for p in files)); print(json.dumps(m,indent=2,default=enc)); print(pd.DataFrame(summary).to_string(index=False))
if __name__=='__main__': main()
