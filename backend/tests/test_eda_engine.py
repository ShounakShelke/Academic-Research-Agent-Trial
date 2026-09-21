import numpy as np
import pandas as pd
from app.models import Dataset
from app.services.eda_service import EDAService

def test_eda_statistical_correctness():
    # Test controlled dataset with known ground truth
    # 10 rows, known mean, std, min, max, correlation
    sample_records = [
        {"x": 1.0, "y": 2.0, "cat": "A"},
        {"x": 2.0, "y": 4.0, "cat": "A"},
        {"x": 3.0, "y": 6.0, "cat": "B"},
        {"x": 4.0, "y": 8.0, "cat": "B"},
        {"x": 5.0, "y": 10.0, "cat": "A"},
    ]
    
    ds = Dataset(
        id="ds-test-eda",
        name="Controlled EDA Test Dataset",
        source="Unit Test",
        rows=5,
        columns_count=3,
        sample_data=sample_records
    )
    
    eda_result = EDAService.compute_eda(ds)
    
    assert eda_result.row_count == 5
    assert eda_result.column_count == 3
    assert "x" in eda_result.descriptive_statistics
    assert "y" in eda_result.descriptive_statistics
    
    # Ground truth mean of [1,2,3,4,5] is 3.0
    assert eda_result.descriptive_statistics["x"]["mean"] == 3.0
    # Ground truth mean of [2,4,6,8,10] is 6.0
    assert eda_result.descriptive_statistics["y"]["mean"] == 6.0
    
    # Correlation between x and y is exactly 1.0 (perfect collinearity)
    assert eda_result.correlation_matrix["x"]["y"] == 1.0

def test_eda_turbofan_dataset_generation():
    ds = Dataset(
        id="ds-turbofan-test",
        name="NASA C-MAPSS Turbofan Prognostics",
        source="NASA",
        rows=500,
        columns_count=26
    )
    
    eda_res = EDAService.compute_eda(ds)
    assert eda_res.row_count >= 500
    assert "s2" in eda_res.sensor_variances
    assert "s3" in eda_res.sensor_variances
    assert eda_res.data_quality_score in ("98/100", "92/100", "99/100")

