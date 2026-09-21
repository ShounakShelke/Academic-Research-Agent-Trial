import pytest
from app.services.stats_service import StatisticsService

def test_welch_t_test_significant_difference():
    group_a = [10.2, 10.5, 10.1, 10.8, 10.3, 10.6]
    group_b = [14.1, 14.5, 13.9, 14.8, 14.2, 14.6]
    
    res = StatisticsService.run_statistical_test("welch_t_test", group_a, group_b, alpha=0.05)
    assert res.is_significant is True
    assert res.p_value < 0.001
    assert res.effect_size_cohens_d is not None
    assert abs(res.effect_size_cohens_d) > 2.0
    assert len(res.confidence_interval_95) == 2

def test_mann_whitney_u_test():
    group_a = [1.0, 2.0, 3.0, 4.0, 5.0]
    group_b = [6.0, 7.0, 8.0, 9.0, 10.0]
    
    res = StatisticsService.run_statistical_test("mann_whitney_u", group_a, group_b)
    assert res.is_significant is True
    assert res.p_value < 0.05

def test_stats_insufficient_sample_size_error():
    with pytest.raises(ValueError):
        StatisticsService.run_statistical_test("welch_t_test", [1.0], [2.0, 3.0])

