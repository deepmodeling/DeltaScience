"""Keep native completion reward and expose existing scientific diagnostics."""
import json
import math
import os
from pathlib import Path

def export(logbase):
    logbase = Path(logbase)
    report = json.loads((logbase/'bioiq-adapter/adapter_result.json').read_text())
    if report.get('status') not in {'accepted', 'rejected'}:
        raise RuntimeError('Original grader did not complete')
    reward = float((logbase/'reward.txt').read_text())
    if not math.isfinite(reward) or reward not in (0, 1):
        raise ValueError('Expected original binary completion reward')
    result = json.loads((logbase/'bioiq-adapter/source_result.json').read_text())
    metrics = {'reward': reward, 'original_completion': reward}
    for field in ('scientific_diagnostic_fraction', 'scientific_score', 'score',
                  'test_rmse', 'test_mae', 'test_r2', 'threshold',
                  'training_mean_test_baseline_rmse'):
        value = result.get(field)
        if type(value) in (int, float) and math.isfinite(value):
            metrics['native_' + field] = value
    (logbase/'reward.json').write_text(json.dumps(metrics, allow_nan=False)+'\n')
    return metrics

if __name__ == '__main__':
    print(json.dumps(export(os.environ.get('BIOIQ_LOG_BASE', '/logs/verifier'))))
