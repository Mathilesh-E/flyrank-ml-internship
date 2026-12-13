import unittest
import numpy as np
import pandas as pd
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "work" / "src"))
import flyrank_pipeline as fp

class PipelineRegressionTests(unittest.TestCase):
    def sample(self, n=120):
        rng=np.random.default_rng(7)
        clients=np.repeat([f"c{i}" for i in range(12)], n//12)
        y=np.tile([0,1], n//2)
        imp=rng.integers(50,5000,n)
        clk=np.maximum(0,(imp*rng.uniform(.005,.12,n)).astype(int))
        pos=rng.uniform(1,25,n)
        ctr=100*clk/imp
        return pd.DataFrame({
            "client_hash_id":clients,
            "content_hash_id":[f"p{i}" for i in range(n)],
            "gsc_impressions_pre15":imp.astype(str),
            "gsc_clicks_pre15":clk.astype(str),
            "gsc_avg_position_pre15":pd.Categorical(np.round(pos,2).astype(str)),
            "gsc_ctr_pre15":ctr,
            "observed_days_pre15":15,
            "impressions_second_half":imp,
            "observed_days_second_half":15,
            "is_declining_proxy":y,
            "position_band":pd.Categorical(["top_3"]*n)
        })

    def test_categorical_rule_scores_are_finite_numeric(self):
        df=self.sample()
        scores=fp.rule_scores(df.iloc[:80],df.iloc[80:])
        self.assertEqual(scores.dtype, np.dtype("float64"))
        self.assertEqual(len(scores),40)
        self.assertTrue(np.isfinite(scores).all())

    def test_model_matrix_uses_only_five_numeric_features(self):
        x=fp.matrix(self.sample())
        self.assertEqual(list(x.columns),fp.FEATURES)
        self.assertTrue(all(pd.api.types.is_numeric_dtype(x[c]) for c in x.columns))

    def test_feature_contract_rejects_no_allowed_feature(self):
        df=self.sample()
        receipt=fp.audit(df)
        self.assertEqual(receipt["rows"],120)
        self.assertEqual(receipt["clients"],12)
        self.assertEqual(receipt["features"],fp.FEATURES)

    def test_precision_at_k(self):
        self.assertAlmostEqual(fp.p_at_k([1,0,1,0],[.9,.8,.7,.1],2),.5)


    def test_five_fold_grouped_oof_covers_rows_without_overlap(self):
        df=self.sample()
        result=fp.evaluate_grouped_oof(df,n_splits=5)
        self.assertEqual(result["metrics"]["folds"],5)
        self.assertEqual(result["metrics"]["client_overlap"],0)
        self.assertTrue(np.isfinite(result["model_scores"]).all())
        self.assertTrue(np.isfinite(result["rule_scores"]).all())
        self.assertEqual(len(result["model_scores"]),len(df))

    def test_winner_queue_keeps_private_ids_but_marks_ranker(self):
        df=self.sample()
        result=fp.evaluate_grouped_oof(df,n_splits=5)
        q=fp.ranked_queue(df,result)
        self.assertIn("client_hash_id",q.columns)
        self.assertIn("selected_ranker",q.columns)
        self.assertTrue(q["rank"].is_monotonic_increasing)

    def test_grouped_evaluation_has_no_client_overlap(self):
        result=fp.evaluate(self.sample(),grouped=True)
        self.assertEqual(result["metrics"]["client_overlap"],0)
        self.assertGreater(result["metrics"]["test_rows"],0)

if __name__=="__main__":
    unittest.main()
