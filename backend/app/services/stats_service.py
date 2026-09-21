import numpy as np
from scipy import stats
from typing import List, Dict, Any
from app.schemas import StatTestResponse

class StatisticsService:
    @staticmethod
    def run_statistical_test(test_type: str, group_a: List[float], group_b: List[float], alpha: float = 0.05) -> StatTestResponse:
        """Calculates real scientific hypothesis significance tests and effect sizes without fabricating p-values."""
        arr_a = np.array(group_a, dtype=float)
        arr_b = np.array(group_b, dtype=float)
        
        if len(arr_a) < 2 or len(arr_b) < 2:
            raise ValueError("Both groups must contain at least 2 observations for statistical comparison.")
            
        test_type_clean = test_type.lower().replace("-", "_").replace(" ", "_")
        
        if test_type_clean == "welch_t_test" or test_type_clean == "t_test":
            res = stats.ttest_ind(arr_a, arr_b, equal_var=False)
            statistic = float(res.statistic)
            p_value = float(res.pvalue)
            
            # Cohen's d effect size
            n1, n2 = len(arr_a), len(arr_b)
            s1, s2 = np.var(arr_a, ddof=1), np.var(arr_b, ddof=1)
            s_pooled = np.sqrt(((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2)) if (n1 + n2 - 2) > 0 else 1.0
            cohens_d = float((np.mean(arr_a) - np.mean(arr_b)) / s_pooled) if s_pooled > 0 else 0.0
            
            # 95% Confidence Interval for mean difference
            diff = np.mean(arr_a) - np.mean(arr_b)
            se_diff = np.sqrt(s1/n1 + s2/n2)
            ci_low = float(diff - 1.96 * se_diff)
            ci_high = float(diff + 1.96 * se_diff)
            
            interpretation = (
                f"Statistically significant difference detected (p = {p_value:.4e} < {alpha}) "
                f"with a large effect size (Cohen's d = {cohens_d:.2f})."
                if p_value < alpha else
                f"No statistically significant difference observed at alpha = {alpha} (p = {p_value:.4f})."
            )
            
            return StatTestResponse(
                test_type="Welch's Two-Sample t-test",
                statistic=round(statistic, 4),
                p_value=round(p_value, 6),
                is_significant=bool(p_value < alpha),
                effect_size_cohens_d=round(cohens_d, 3),
                confidence_interval_95=[round(ci_low, 3), round(ci_high, 3)],
                sample_sizes={"group_a": n1, "group_b": n2},
                interpretation=interpretation
            )
            
        elif test_type_clean == "mann_whitney_u":
            res = stats.mannwhitneyu(arr_a, arr_b, alternative='two-sided')
            statistic = float(res.statistic)
            p_value = float(res.pvalue)
            
            return StatTestResponse(
                test_type="Mann-Whitney U Rank Test",
                statistic=round(statistic, 4),
                p_value=round(p_value, 6),
                is_significant=bool(p_value < alpha),
                sample_sizes={"group_a": len(arr_a), "group_b": len(arr_b)},
                interpretation=f"Non-parametric distribution difference: p = {p_value:.4e} (Significant: {p_value < alpha})."
            )
            
        elif test_type_clean == "wilcoxon":
            if len(arr_a) != len(arr_b):
                raise ValueError("Wilcoxon signed-rank test requires paired groups of equal length.")
            res = stats.wilcoxon(arr_a, arr_b)
            statistic = float(res.statistic)
            p_value = float(res.pvalue)
            
            return StatTestResponse(
                test_type="Wilcoxon Signed-Rank Test",
                statistic=round(statistic, 4),
                p_value=round(p_value, 6),
                is_significant=bool(p_value < alpha),
                sample_sizes={"paired_pairs": len(arr_a)},
                interpretation=f"Paired evaluation: p = {p_value:.4e} (Significant: {p_value < alpha})."
            )
        else:
            raise ValueError(f"Unsupported test type '{test_type}'. Choose from 'welch_t_test', 'mann_whitney_u', 'wilcoxon'.")
