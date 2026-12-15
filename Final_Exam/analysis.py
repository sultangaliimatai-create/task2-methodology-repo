"""Secondary analysis of published questionnaire data (Torun & Zorlu, 2026)."""
from pathlib import Path
import hashlib, json, sys, platform, importlib.metadata
from urllib.request import urlretrieve
import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'data/source.xlsx'
SOURCE_URL='https://zenodo.org/records/24116589/files/%C3%87al%C4%B1%C5%9Fma%20verileri.xlsx?download=1'
SOURCE_SHA='b09c78d4d5b3d7408fa99418ab4b3d2d3664990b6c4ff9a7e23590194f690490'
LABELS=[['Tamamen Katılmıyorum.','Katılmıyorum','Kısmen Katılıyorum.','Katılıyorum','Tamamen Katılıyorum.'],['Beni hiç yansıtmıyor','Beni çok az yansıtıyor','Beni biraz yansıtıyor','Beni çoğunlukla yansıtıyor','Beni tamamen yansıtıyor'],['Beni hiç tanımlamıyor.','Beni çoğunlukla tanımlamıyor.','Beni pek tanımlamıyor.','Beni biraz tanımlıyor.','Beni büyük ölçüde tanımlıyor.','Beni tamamıyla tanımlıyor.'],['Nadiren/Hiçbir zaman','Bazen','Sıklıkla','Hemen herzaman/Herzaman']]
SCALES=[('addiction',6,10,[]),('procrastination',16,19,[1,4,7,9,11,13,17]),('self_control',35,16,[7,8,9,10,11]),('impulsivity',51,30,[1,7,8,9,10,12,13,15,20,29,30])]
DURATION={'1 saatten az':'<1 h','1-3 saat arası':'1–3 h','4-6 saat arası':'4–6 h','7 saat ve üzeri':'7+ h'}
ORDER=list(DURATION.values())
QUESTION_GLOSSES=['Spend more time watching short videos than planned', 'Neglect tasks to watch short videos', 'More excitement or curiosity for videos than social interactions', 'Others complain about or criticize my viewing habit', 'Miss school classes because of short videos', 'Short videos cause lower grades', 'Get irritated when interrupted while watching', 'Sacrifice sleep to watch short videos', 'Keep thinking about videos after watching', 'Feel depressed or pessimistic when unable to watch', 'Study lessons regularly', 'Finish assignments or projects at the deadline', 'Stop studying early for more enjoyable activities', 'Have time to review before exams', 'Think of other tasks when starting to study', 'Leave exam preparation until the last day', 'Come to classes prepared', 'Leave boring subjects until the last minute', 'Complete assigned readings before class', 'Take frequent breaks while studying', 'Submit assignments or projects on time', 'Do low-priority tasks when exams approach', 'Follow my study schedule', 'Leave even important subjects until the last day', 'Fail courses because I study at the last minute', 'Fail to finish assignments on time', 'Study all exam topics beforehand', 'Delay assignments for trivial reasons', 'Leave studying to the last minute despite intending to start earlier next time', 'Give full attention to a task', 'Focus on required tasks even if disliked', 'Stay aware of actions when working toward a goal', 'Monitor progress toward goals', 'Concentrate thoughts on difficult work', 'Know which path to follow toward a goal', 'Usually fail to attain important personal goals', 'Doubt my ability to plan for problems', 'Achieved goals mean little to me', 'Think planning is useless', 'Have unclear standards and difficulty deciding how to do a task', 'Appreciate myself when successful', 'Plan and take on hard work for later enjoyment', 'Appreciate myself even without others recognition', 'Enjoy doing something correctly', 'Reward myself for progress', 'Plan tasks carefully', 'Act without thinking', 'Decide quickly', 'Do not worry about things', 'Do not pay attention', 'Have racing thoughts', 'Plan trips well in advance', 'Can control myself', 'Concentrate easily', 'Save money regularly', 'Cannot sit still in classes or games', 'Think carefully', 'Pay attention to job security', 'Say things without thinking', 'Enjoy thinking about complex problems', 'Change jobs frequently', 'Act without thinking', 'Get bored easily by difficult problems', 'Act on a whim', 'Act thoughtfully', 'Move house frequently', 'Shop without thinking', 'Can think about only one thing at a time', 'Change hobbies', 'Spend more than I earn', 'Have unrelated thoughts while thinking', 'More interested in present than future', 'Cannot sit comfortably in class or cinema', 'Like solving puzzles', 'Think about the future']
def alpha(a):
    k=a.shape[1]; return k/(k-1)*(1-a.var(ddof=1).sum()/a.sum(axis=1).var(ddof=1))
def boot(a,rng):
    a=np.asarray(a); return np.quantile(rng.choice(a,(2000,len(a)),replace=True).mean(1),[.025,.975])
def analyze(path=SOURCE):
    for p in ['data','results','figures']: (ROOT/p).mkdir(exist_ok=True)
    if not Path(path).exists():
        if Path(path)!=SOURCE: raise FileNotFoundError(path)
        try: urlretrieve(SOURCE_URL, SOURCE)
        except Exception as exc: raise RuntimeError('Download the source from the DOI and save as data/source.xlsx') from exc
    if hashlib.sha256(Path(path).read_bytes()).hexdigest()!=SOURCE_SHA:
        raise ValueError('Unexpected workbook version: compare the source SHA-256 with README')
    x=pd.read_excel(path)
    if x.shape != (571,81): raise ValueError(f"Unexpected workbook shape: {x.shape}")
    d=pd.DataFrame({'respondent_id':np.arange(1,len(x)+1),'gender':x.iloc[:,1].map({'Kadın':'Female','Erkek':'Male'}),'study_year':x.iloc[:,2].str.extract(r'(\d)')[0].astype(int),'income':x.iloc[:,3].map({'Alt':'Low','Orta':'Middle','Üst':'High'}),'platform':x.iloc[:,4].replace({'Instagran Reels':'Instagram Reels','Tiktok':'TikTok','Whatsapp':'WhatsApp','Youtube Shorts':'YouTube Shorts'}),'duration':x.iloc[:,5].map(DURATION)})
    d['duration_rank']=d.duration.map(dict(zip(ORDER,range(1,5))))
    if not d[['gender','study_year','income','duration_rank']].notna().all().all(): raise ValueError('Missing or unknown required demographic/duration response')
    if x.iloc[:,0].isna().any() or x.iloc[:,0].duplicated().any(): raise ValueError('Missing or duplicate timestamp: inspect rather than auto-delete')
    reliability={}; codebook=[]
    for (name,start,k,reverse),labels in zip(SCALES,LABELS):
        a=x.iloc[:,start:start+k].apply(lambda col:col.map(dict(zip(labels,range(1,len(labels)+1)))))
        if not a.notna().all().all(): raise ValueError(f'Unknown or missing response: {name}')
        a.columns=[f'{name}_{i}' for i in range(1,k+1)]
        for i in reverse: a.iloc[:,i-1]=len(labels)+1-a.iloc[:,i-1]
        for i,c in enumerate(a.columns,1): codebook.append({'column':c,'source_question':x.columns[start+i-1],'english_gloss':QUESTION_GLOSSES[start+i-1-6],'scale_min':1,'scale_max':len(labels),'reverse':i in reverse})
        d=pd.concat([d,a],axis=1); d[name]=a.mean(axis=1); reliability[name]=float(alpha(a))
    d['data_type']='published_survey'; d.to_csv(ROOT/'data/processed_english.csv',index=False); pd.DataFrame(codebook).to_csv(ROOT/'data/codebook.csv',index=False)
    rng=np.random.default_rng(42); y=d.procrastination; a=d.addiction
    r=stats.pearsonr(a,y); ci=r.confidence_interval(); s=stats.spearmanr(a,y); dur=stats.spearmanr(d.duration_rank,y)
    idx=rng.integers(0,len(d),(2000,len(d))); br=np.array([np.corrcoef(a.to_numpy()[i],y.to_numpy()[i])[0,1] for i in idx]); bci=np.quantile(br,[.025,.975])
    groups=[]
    for g in ORDER:
        v=y[d.duration==g]; lo,hi=boot(v,rng); groups.append(dict(duration=g,n=len(v),mean=v.mean(),sd=v.std(),median=v.median(),lo=lo,hi=hi))
    gs=pd.DataFrame(groups); gs.to_csv(ROOT/'results/groups.csv',index=False)
    high=y[d.duration_rank>=3]; low=y[d.duration_rank==1]; w=stats.ttest_ind(high,low,equal_var=False); wc=w.confidence_interval()
    model=smf.ols('procrastination ~ addiction + C(gender) + C(study_year) + C(income)',d).fit(cov_type='HC3')
    extended=smf.ols('procrastination ~ addiction + C(gender) + C(study_year) + C(income) + self_control + impulsivity',d).fit(cov_type='HC3')
    base=smf.ols('procrastination ~ addiction',d).fit(); quad=smf.ols('procrastination ~ addiction + I(addiction**2)',d).fit(cov_type='HC3'); cooks=base.get_influence().cooks_distance[0]; k=int(np.argmax(cooks)); omit=stats.pearsonr(a.drop(k),y.drop(k)).statistic
    def reg(m): return dict(beta=m.params['addiction'],lo=m.conf_int().loc['addiction',0],hi=m.conf_int().loc['addiction',1],p=m.pvalues['addiction'],r2=m.rsquared)
    unique=~x.iloc[:,1:].duplicated(); sensitivity=stats.pearsonr(a[unique],y[unique]); metrics=dict(n=len(d),duplicate_sensitivity_n=int(unique.sum()),duplicate_sensitivity_r=sensitivity.statistic,missing_platform=int(d.platform.isna().sum()),duplicate_response_patterns=int(x.iloc[:,1:].duplicated().sum()),sha256=hashlib.sha256(Path(path).read_bytes()).hexdigest(),alpha=reliability,pearson_r=r.statistic,pearson_p=r.pvalue,pearson_ci=list(ci),pearson_boot_ci=list(bci),spearman_r=s.statistic,spearman_p=s.pvalue,duration_rho=dur.statistic,duration_p=dur.pvalue,high_n=len(high),low_n=len(low),delta=high.mean()-low.mean(),welch_t=w.statistic,welch_df=w.df,welch_p=w.pvalue,welch_ci=list(wc),adjusted=reg(model),exploratory=reg(extended),quadratic_p=quad.pvalues['I(addiction ** 2)'],max_cook=float(cooks.max()),r_without_max_cook=omit,score_at_bounds=int(y.isin([1,5]).sum()),gender_counts=d.gender.value_counts().to_dict(),means={c:float(d[c].mean()) for c in reliability})
    # Baselines: intercept-only, addiction-only, demographic-only, combined.
    formulas={'mean_only':'procrastination ~ 1','addiction_only':'procrastination ~ addiction','demographics_only':'procrastination ~ C(gender) + C(study_year) + C(income)','combined':'procrastination ~ addiction + C(gender) + C(study_year) + C(income)'}
    pattern_ids=pd.util.hash_pandas_object(x.iloc[:,1:],index=False).to_numpy()
    fold_groups=np.array_split(np.random.default_rng(2026).permutation(pd.unique(pattern_ids)),5)
    folds=[np.flatnonzero(np.isin(pattern_ids,group)) for group in fold_groups]
    pd.DataFrame({"respondent_id":d.respondent_id,"fold":np.concatenate([np.full(len(f),j+1) for j,f in enumerate(folds)])[np.argsort(np.concatenate(folds))]}).to_csv(ROOT/"results/cv_folds.csv",index=False)
    comparisons=[]
    for name,formula in formulas.items():
        pred=np.empty(len(d))
        for test in folds:
            train=np.setdiff1d(np.arange(len(d)),test)
            pred[test]=smf.ols(formula,d.iloc[train]).fit().predict(d.iloc[test])
        fit=smf.ols(formula,d).fit()
        comparisons.append({'model':name,'in_sample_r2':fit.rsquared,'cv_rmse':float(np.sqrt(np.mean((y-pred)**2)))})
    pd.DataFrame(comparisons).to_csv(ROOT/'results/baselines.csv',index=False)
    metrics['baselines']=comparisons
    metrics['overlap_sensitivity_r']=float(stats.pearsonr(d[[f'addiction_{i}' for i in [1,3,4,7,8,9,10]]].mean(axis=1),y).statistic)
    (ROOT/'results/environment.txt').write_text('Python '+platform.python_version()+'\n'+'\n'.join(f'{name} {importlib.metadata.version(name)}' for name in ['numpy','pandas','scipy','matplotlib','statsmodels','openpyxl'])+'\n')
    (ROOT/'results/metrics.json').write_text(json.dumps(metrics,indent=2)); print(json.dumps(metrics,indent=2)); print(gs.to_string(index=False))
    plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    def save(fig,name): fig.tight_layout(); fig.savefig(ROOT/f'figures/{name}.png',dpi=240); plt.close(fig)
    fig,ax=plt.subplots(figsize=(5.3,3.1)); grid=np.linspace(a.min(),a.max(),80); lines=np.array([np.polyval(np.polyfit(a.to_numpy()[i],y.to_numpy()[i],1),grid) for i in idx]); lo,hi=np.quantile(lines,[.025,.975],axis=0); ax.scatter(a,y,s=11,alpha=.24,color='#176b87'); ax.plot(grid,np.polyval(np.polyfit(a,y,1),grid),color='#142f4c'); ax.fill_between(grid,lo,hi,color='#176b87',alpha=.22); ax.set(xlabel='Short-video addiction (mean 1–5)',ylabel='Academic procrastination (mean 1–5)'); save(fig,'association')
    fig,ax=plt.subplots(figsize=(5.3,3.1)); ax.boxplot([y[d.duration==g] for g in ORDER],tick_labels=[f'{g}\n(n={n})' for g,n in zip(ORDER,gs.n)],showfliers=False); ax.errorbar(range(1,5),gs['mean'],yerr=[gs['mean']-gs.lo,gs.hi-gs['mean']],fmt='D',color='#b44e27',capsize=4); ax.set(ylabel='Academic procrastination (1–5)',xlabel='Daily viewing category'); save(fig,'groups')
    return metrics
if __name__=='__main__': analyze(Path(sys.argv[1]) if len(sys.argv)>1 else SOURCE)
