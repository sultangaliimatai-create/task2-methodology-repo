"""Verify released statistics against pinned expected results and independent formulas."""
import json, math, hashlib
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
ROOT=Path(__file__).resolve().parent

def compare(a,b,path='root'):
    if isinstance(a,dict):
        assert a.keys()==b.keys(),path
        for k in a: compare(a[k],b[k],path+'.'+k)
    elif isinstance(a,list):
        assert len(a)==len(b),path
        for i,(x,y) in enumerate(zip(a,b)): compare(x,y,f'{path}[{i}]')
    elif isinstance(a,(int,float)) and not isinstance(a,bool):
        assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-12),f'{path}: {a} != {b}'
    else: assert a==b,path

def main():
    for current,expected in [('results/metrics.json','metrics.json'),('simulation/results/metrics.json','simulation_metrics.json')]:
        compare(json.loads((ROOT/current).read_text()),json.loads((ROOT/'expected'/expected).read_text()))
    for current,expected in [('results/groups.csv','groups.csv'),('results/baselines.csv','baselines.csv'),('simulation/results/monte_carlo_summary.csv','monte_carlo_summary.csv')]:
        pd.testing.assert_frame_equal(pd.read_csv(ROOT/current),pd.read_csv(ROOT/'expected'/expected),rtol=1e-9,atol=1e-12)
    d=pd.read_csv(ROOT/'data/processed_english.csv'); m=json.loads((ROOT/'results/metrics.json').read_text()); x=d.addiction.to_numpy(); y=d.procrastination.to_numpy()
    r=np.dot(x-x.mean(),y-y.mean())/np.sqrt(np.sum((x-x.mean())**2)*np.sum((y-y.mean())**2)); compare(m['pearson_r'],r,'independent Pearson')
    for name,k in [('addiction',10),('procrastination',19),('self_control',16),('impulsivity',30)]:
        a=d[[f'{name}_{i}' for i in range(1,k+1)]].to_numpy(); alpha=k/(k-1)*(1-np.trace(np.cov(a,rowvar=False))/np.cov(a,rowvar=False).sum()); compare(m['alpha'][name],alpha,'independent alpha '+name)
    a=y[d.duration_rank>=3]; b=y[d.duration_rank==1]; va=np.var(a,ddof=1)/len(a); vb=np.var(b,ddof=1)/len(b); delta=a.mean()-b.mean(); se=np.sqrt(va+vb); df=(va+vb)**2/(va**2/(len(a)-1)+vb**2/(len(b)-1)); t=delta/se
    for key,value in [('delta',delta),('welch_t',t),('welch_df',df),('welch_p',2*stats.t.sf(abs(t),df))]: compare(m[key],value,'independent '+key)
    compare(m['welch_ci'],list(delta+np.array([-1,1])*stats.t.ppf(.975,df)*se),'independent Welch CI')
    # Verify that the simulation's raw trial logs reproduce the claimed rejection rates.
    mc=pd.read_csv(ROOT/'simulation/results/monte_carlo.csv'); assert len(mc)==4000
    summary=pd.read_csv(ROOT/'simulation/results/monte_carlo_summary.csv')
    for _,row in summary.iterrows():
        s=mc[mc.scenario==row.scenario]; assert len(s)==2000
        compare(row.pearson_reject,float((s.r_p<.05).mean()),'MC Pearson'); compare(row.welch_reject,float((s.welch_p.dropna()<.05).mean()),'MC Welch')
    # Fold integrity: identical patterns must never occur across train/test folds.
    from survey_source import read_survey, digest
    from analysis import SCALES,LABELS
    raw=read_survey(LABELS); hashes=pd.util.hash_pandas_object(raw.iloc[:,1:],index=False); folds=pd.read_csv(ROOT/'results/cv_folds.csv'); assert folds.respondent_id.tolist()==list(range(1,572)); assert len(folds.fold.unique())==5; assert pd.DataFrame({'pattern':hashes,'fold':folds.fold}).groupby('pattern').fold.nunique().max()==1
    # Verify all 42,825 item recodes, not just selected examples.
    from analysis import SCALES,LABELS
    for (name,start,k,reverse),labels in zip(SCALES,LABELS):
        mapping={label:i+1 for i,label in enumerate(labels)}
        for i in range(1,k+1):
            actual=raw.iloc[:,start+i-1].map(mapping).to_numpy()
            if i in reverse: actual=len(labels)+1-actual
            np.testing.assert_array_equal(actual,d[f'{name}_{i}'].to_numpy())
        np.testing.assert_allclose(d[name],d[[f'{name}_{i}' for i in range(1,k+1)]].mean(axis=1),rtol=0,atol=1e-12)
    assert digest(raw)==m['survey_sha256']
    rho_gap=stats.spearmanr(x,y).statistic-stats.spearmanr(d.duration_rank,y).statistic
    compare(m['rank_gap']['estimate'],rho_gap,'rank gap')
    # Independent least-squares reconstruction on the saved fold assignments.
    demo=pd.get_dummies(d[['gender','study_year','income']].astype(str),drop_first=True,dtype=float).to_numpy()
    one=np.ones(len(y))
    designs={'mean_only':one[:,None], 'demographics_only':np.c_[one,demo],
             'addiction_only':np.c_[one,x], 'combined':np.c_[one,demo,x]}
    for row in m['baselines']:
        design=designs[row['model']]
        pred=np.empty(len(y))
        for f in range(1,6):
            test=folds.fold.to_numpy()==f
            coefs=np.linalg.lstsq(design[~test],y[~test],rcond=None)[0]
            pred[test]=design[test]@coefs
        compare(row['cv_rmse'],np.sqrt(np.mean((y-pred)**2)),row['model'])
    # Check rounded anchor values in editable manuscript, independently of snapshot.
    tex=(ROOT/'paper/main.tex').read_text(encoding='utf-8');
    for anchor in [f"r={m['pearson_r']:.3f}",f"{m['delta']:.3f}",f"{m['adjusted']['beta']:.3f}",f"{m['overlap_sensitivity_r']:.3f}",f"{m['baselines'][0]['cv_rmse']:.3f}".lstrip('0'),f"{m['baselines'][3]['cv_rmse']:.3f}".lstrip('0')]: assert anchor in tex,anchor
    for value in [m['rank_gap']['estimate'],*m['rank_gap']['ci']]:
        assert f"{value:.3f}" in tex
    for row in m['baselines']:
        assert f"{row['in_sample_r2']:.3f}"[1:]+" & "+f"{row['cv_rmse']:.3f}"[1:] in tex
    print('PASS: expected JSON/CSV, independent Pearson/alpha/Welch, Monte Carlo logs, grouped folds, survey digest, CV RMSE and paired rank gap and manuscript anchors.')
if __name__=='__main__': main()
