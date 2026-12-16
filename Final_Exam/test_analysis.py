import unittest
from survey_source import read_survey
import pandas as pd
import numpy as np
from analysis import ROOT, alpha, LABELS, SCALES
class TestData(unittest.TestCase):
    def test_processed(self):
        d=pd.read_csv(ROOT/'data/processed_english.csv'); self.assertEqual(len(d),571); self.assertEqual(d.respondent_id.nunique(),571); self.assertTrue(d.duration_rank.between(1,4).all()); self.assertEqual(d.platform.isna().sum(),1); self.assertNotIn('Zaman damgası',d.columns)
    def test_scoring(self):
        raw=read_survey(LABELS); d=pd.read_csv(ROOT/'data/processed_english.csv'); self.assertEqual(d.procrastination_1.iloc[0],6-(LABELS[1].index(raw.iloc[0,16])+1)); self.assertEqual(d.addiction_1.iloc[0],LABELS[0].index(raw.iloc[0,6])+1)
    def test_alpha(self):
        self.assertAlmostEqual(alpha(pd.DataFrame({'a':[1,2,3],'b':[1,2,3]})),1)
    def test_ranges(self):
        d=pd.read_csv(ROOT/'data/processed_english.csv'); self.assertTrue(d.procrastination.between(1,5).all()); self.assertTrue(d.addiction.between(1,5).all()); self.assertTrue(d.self_control.between(1,6).all()); self.assertTrue(d.impulsivity.between(1,4).all())
if __name__=='__main__': unittest.main()
