import pytest
import ai.matrix as mod

CASES = [
    ("mtx_cartesian_expand", (1,)),
    ("mtx_param_snapshot", (1,)),
    ("mtx_result_index", (1,)),
    ("mtx_retry_subset", (1,)),
    ("mtx_keep_done", (1,)),
    ("mtx_progress_sum", (1,)),
    ("load_matrix", (1,)),
    ("build_matrix", (1,)),
    ("render_matrix", (1,)),
    ("validate_matrix", (1,)),
    ("metrics_matrix", (1,)),
    ("audit_matrix", (1,)),
    ("fallback_matrix", (1,)),
    ("determinism_matrix", (1,)),
    ("replay_matrix", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
