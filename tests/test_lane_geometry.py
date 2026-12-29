"""Phase 1 lane annotation geometry; no neural-network inference."""
import numpy as np
import pytest

from bdd_lane_geometry import fixed_rows, horizontal_intersections, sample_rows


def test_row_sampling():
    np.testing.assert_allclose(fixed_rows(5, 100), [100, 75, 50, 25, 0])


@pytest.mark.parametrize(
    "polyline, y, expected",
    [
        ([(0, 0), (10, 10)], 4, [4]),
        ([(0, 0), (10, 10), (20, 0)], 5, [5, 15]),
        ([(0, 0), (10, 10), (20, 0)], 10, [10]),
        ([(0, 5), (10, 5)], 5, [0, 10]),
        ([(0, 0), (10, 10)], 11, []),
    ],
)
def test_horizontal_intersections(polyline, y, expected):
    assert horizontal_intersections(polyline, y) == pytest.approx(expected)


def test_sample_rows_keeps_row_indices_and_missing_hits():
    rows = sample_rows([(0, 0), (10, 10)], [10, 5, 11])
    assert [r.row_index for r in rows] == [0, 1, 2]
    assert [r.y for r in rows] == [10, 5, 11]
    assert [r.xs for r in rows] == [(10,), (5,), ()]
