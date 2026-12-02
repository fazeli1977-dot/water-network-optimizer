import pytest
from water_network_optimizer.hydraulics import (
    flow_velocity,
    head_loss_hazen_williams,
    select_optimal_diameter,
)

def test_flow_velocity():
    flow = 0.05
    d = 0.2
    v = flow_velocity(flow, d)
    assert 1.5 < v < 1.6

def test_head_loss_zero_flow():
    assert head_loss_hazen_williams(0.0, 0.2, 500.0) == 0.0

def test_optimal_diameter_selection():
    d_mm, v, hf = select_optimal_diameter(flow_lps=40.0, length_m=500.0)
    assert d_mm in [150.0, 200.0]
    assert 0.6 <= v <= 2.5
    assert hf > 0


def test_oversized_flow_reports_nonzero_head_loss():
    from water_network_optimizer.hydraulics import select_optimal_diameter
    d, v, hf = select_optimal_diameter(2000, 100)
    assert d == 500.0 and hf > 0


@pytest.mark.parametrize(
    "flow, diameter",
    [(-0.1, 0.2), (0.1, 0.0), (float("nan"), 0.2)],
)
def test_flow_velocity_rejects_invalid_inputs(flow, diameter):
    with pytest.raises(ValueError):
        flow_velocity(flow, diameter)


@pytest.mark.parametrize(
    "flow, diameter, length, roughness",
    [
        (0.0, 0.0, 100.0, 130.0),
        (0.1, 0.2, -1.0, 130.0),
        (0.1, 0.2, 100.0, 0.0),
    ],
)
def test_head_loss_rejects_invalid_inputs(flow, diameter, length, roughness):
    with pytest.raises(ValueError):
        head_loss_hazen_williams(flow, diameter, length, roughness)


def test_diameter_selection_rejects_invalid_velocity_band():
    with pytest.raises(ValueError, match="min_v must be less than or equal to max_v"):
        select_optimal_diameter(40.0, 100.0, min_v=2.0, max_v=1.0)

