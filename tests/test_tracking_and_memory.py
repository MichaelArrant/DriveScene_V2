"""Phases 4 and 5: metric accounting, tracker math, and actor-memory logic."""
import numpy as np
import pytest

from drivescene_tracker import CV, selftest as tracker_selftest
from phase4_diagnostic_metrics import iou, synthetic
from phase5_actor_pilot import Memory, selftest as memory_selftest


@pytest.mark.parametrize(
    "box, expected",
    [([0, 0, 10, 10], 1.0), ([5, 0, 15, 10], 1 / 3), ([10, 0, 20, 10], 0.0)],
)
def test_iou_known_overlap(box, expected):
    assert iou([0, 0, 10, 10], box) == pytest.approx(expected)


def test_constant_velocity_prediction():
    state = CV([10.0, -2.0], np.eye(2), [1, 1], [0, 0])
    state.x[2:] = [3.0, -4.0]
    state.predict(2.0)
    np.testing.assert_allclose(state.x, [16.0, -10.0, 3.0, -4.0])


def test_kalman_scalar_update():
    # Prior variance 4, measurement variance 1: gain 4/5.
    state = CV([10.0], np.array([[4.0]]), [1], [0])
    state.update([15.0], np.array([[1.0]]))
    assert state.x[0] == pytest.approx(14.0)
    assert state.P[0, 0] == pytest.approx(0.8)


def test_existing_phase4_metric_synthetic_checks():
    results = synthetic()
    assert set(results) == {
        "perfect", "switch", "miss_and_reacquire", "scene_reset",
        "ignore_and_class", "empty", "crossing", "ego_transform",
    }
    assert results["switch"]["id_switches"] == 2
    assert results["perfect"]["idf1"] == pytest.approx(1.0)
    assert results["ego_transform"]["roundtrip_error"] < 1e-10


def test_existing_phase4_tracker_synthetic_checks():
    results = tracker_selftest()
    assert set(results) == {
        "variable_dt", "closed_form_update", "missing_covariance_growth",
        "gap_recovery", "expiration", "class_gate", "low_confidence_recovery",
        "geometry_disambiguation", "missing_metric_fallback", "empty_frame",
    }
    assert all(results.values())


def test_existing_phase5_memory_synthetic_checks():
    results = memory_selftest()
    assert set(results) == {
        "observed_label", "missing_uncertainty_growth", "ttl_expiry",
        "adaptive_hit_gate", "observed_only", "missing_metric",
    }
    assert all(results.values())


def test_remembered_state_is_not_a_new_observation():
    memory = Memory("fixed", [2] * 5, 1)
    obs = dict(
        id=4, class_id=2, box=[0, 0, 20, 20],
        det=dict(valid="1", global_x="8", global_y="3", global_z="1",
                 z="8", confidence=".9"),
    )
    assert memory.step(0, [obs])[0]["status"] == "observed"
    remembered = memory.step(0.75, [])[0]
    assert remembered["status"] == "hypothesis"
    assert remembered["age_s"] == pytest.approx(0.75)
    assert remembered["global_x"] == pytest.approx(8)
    assert remembered["global_y"] == pytest.approx(3)
    assert memory.step(1.25, []) == []
