"""Phase 9 coordinate adapter; does not require the CARLA simulator."""
import numpy as np
import pytest

from phase9_carla_geometry import (
    apply, backproject, calibration_matrix, ds_world_from_optical,
    ds_world_points, project,
)


def test_intrinsics_90_degree_horizontal_fov():
    K = calibration_matrix(1600, 900, 90)
    np.testing.assert_allclose(K, [[800, 0, 800], [0, 800, 450], [0, 0, 1]])


def test_known_projection_and_depth():
    K = calibration_matrix(1600, 900, 90)
    points = [[0, 0, 10], [2, 0, 10], [0, 2, 10]]
    pixels, valid = project(points, K)
    assert valid.all()
    np.testing.assert_allclose(pixels, [[800, 450], [960, 450], [800, 610]])
    np.testing.assert_allclose(backproject(pixels, [10, 10, 10], K), points, atol=1e-10)


def test_points_behind_camera_are_invalid():
    K = calibration_matrix(1600, 900, 90)
    pixels, valid = project([[0, 0, -1], [0, 0, 0]], K)
    assert not valid.any()
    assert np.isnan(pixels).all()


def test_backproject_rejects_nonpositive_depth():
    K = calibration_matrix(1600, 900, 90)
    with pytest.raises(ValueError):
        backproject([[800, 450]], [0], K)


def test_carla_right_to_drivescene_left_convention():
    np.testing.assert_allclose(ds_world_points([[5, 2, 1]]), [[5, -2, 1]])
    # Optical point 2 m right, 1 m down, 10 m forward maps into DS world.
    transform = ds_world_from_optical(np.eye(4))
    np.testing.assert_allclose(apply(transform, [[2, 1, 10]]), [[10, -2, -1]])
