from scipy import stats


def run_statistical_test(a: list[float], b: list[float], test: str = "welch") -> dict:
    if test == "mann-whitney":
        statistic, p_value = stats.mannwhitneyu(a, b, alternative="two-sided")
    elif test == "wilcoxon":
        statistic, p_value = stats.wilcoxon(a, b)
    else:
        statistic, p_value = stats.ttest_ind(a, b, equal_var=False)
    effect = _cohens_d(a, b)
    return {"test": test, "statistic": float(statistic), "pValue": float(p_value), "cohensD": effect}


def _cohens_d(a: list[float], b: list[float]) -> float:
    pooled = (((len(a) - 1) * stats.tvar(a) + (len(b) - 1) * stats.tvar(b)) / (len(a) + len(b) - 2)) ** 0.5
    return float((stats.tmean(a) - stats.tmean(b)) / pooled) if pooled else 0.0
