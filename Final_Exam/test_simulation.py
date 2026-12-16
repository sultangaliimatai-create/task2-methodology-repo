import sys, unittest
from pathlib import Path
import pandas as pd
from simulation import generate,clean,X,Y
class Validation(unittest.TestCase):
    def test_seed(self):
        d,a=clean(generate()); self.assertEqual(a,dict(loaded=120,invalid=0,duplicates=0,retained=120)); self.assertEqual(d.group.value_counts().to_dict(),{'Middle':81,'Baseline':32,'Heavy':7})
    def test_invalid_and_duplicate(self):
        d=generate().iloc[:1].copy(); rows=[d,d.copy()]
        for col,value in [(X,-1),(X,9),(Y,6),(Y,float('nan')),('during_study','Maybe'),('study_year',5),('student_id',None),('data_type','real')]:
            r=d.copy(); r['student_id']='bad'+str(len(rows)); r[col]=value; rows.append(r)
        out,a=clean(pd.concat(rows,ignore_index=True)); self.assertEqual(a,dict(loaded=10,invalid=8,duplicates=1,retained=1))
    def test_missing_column(self):
        with self.assertRaises(ValueError): clean(generate().drop(columns=[Y]))
    def test_cutoffs(self):
        d=generate(n=4); d[X]=[1,1.01,3,3.01]; self.assertEqual(clean(d)[0].group.astype(str).tolist(),['Baseline','Middle','Middle','Heavy'])
if __name__=='__main__': unittest.main()
