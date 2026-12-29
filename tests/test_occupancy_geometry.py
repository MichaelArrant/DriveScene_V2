"""Phase 3 half-meter grid coordinate and state contracts."""
import numpy as np
import pytest

from phase3_occupancy_grid import DEFAULT_PHASE3_GRID as GRID, OccupancyGridSpec, OccupancyState


def test_default_shape_and_initial_state():
    assert GRID.shape == (160, 100)
    cells = GRID.empty_grid()
    assert cells.shape == (160, 100)
    assert np.all(cells == OccupancyState.UNKNOWN)
    assert len({OccupancyState.UNKNOWN, OccupancyState.FREE, OccupancyState.OCCUPIED}) == 3


def test_known_position_and_left_right_convention():
    # 2 m forward and 1 m left of ego -> forward row 4, lateral column 52.
    row, col, valid = GRID.ego_xy_to_grid(2.0, 1.0)
    assert valid and (row, col) == (4, 52)
    row, col, valid = GRID.ego_xy_to_grid(2.0, -1.0)
    assert valid and (row, col) == (4, 48)


def test_half_open_bounds():
    x = [0, 79.999, 80, -0.001, 1, 1]
    y = [-25, 24.999, 0, 0, 25, -25.001]
    _, _, valid = GRID.ego_xy_to_grid(x, y)
    np.testing.assert_array_equal(valid, [True, True, False, False, False, False])


def test_cell_centers_round_trip():
    row, col = np.indices(GRID.shape)
    x, y = GRID.grid_to_ego_center(row, col)
    assert (x[0, 0], y[0, 0]) == (0.25, -24.75)
    assert (x[-1, -1], y[-1, -1]) == (79.75, 24.75)
    recovered_row, recovered_col, valid = GRID.ego_xy_to_grid(x, y)
    np.testing.assert_array_equal(recovered_row, row)
    np.testing.assert_array_equal(recovered_col, col)
    assert valid.all()


@pytest.mark.parametrize("kwargs", [{"resolution_m": 0}, {"x_max_m": 0}, {"resolution_m": 0.3}])
def test_invalid_grid_rejected(kwargs):
    with pytest.raises(ValueError):
        OccupancyGridSpec(**kwargs)


@pytest.mark.parametrize("row,col", [(-1, 0), (160, 0), (0, 100)])
def test_invalid_cell_index_rejected(row, col):
    with pytest.raises(IndexError):
        GRID.grid_to_ego_center(row, col)
