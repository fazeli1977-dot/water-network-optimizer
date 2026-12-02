import math

STANDARD_DIAMETERS_MM = [25.0, 32.0, 40.0, 50.0, 65.0, 80.0, 100.0, 125.0, 150.0, 200.0, 250.0, 300.0, 350.0, 400.0, 500.0]


def _validate_finite(name, value):
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")


def flow_velocity(flow_m3s, diameter_m):
    _validate_finite("flow_m3s", flow_m3s)
    _validate_finite("diameter_m", diameter_m)
    if flow_m3s < 0:
        raise ValueError("flow_m3s must be non-negative")
    if diameter_m <= 0:
        raise ValueError("diameter_m must be positive")
    return flow_m3s / ((math.pi / 4.0) * (diameter_m ** 2))


def head_loss_hazen_williams(flow_m3s, diameter_m, length_m, roughness_c=130.0):
    for name, value in (
        ("flow_m3s", flow_m3s),
        ("diameter_m", diameter_m),
        ("length_m", length_m),
        ("roughness_c", roughness_c),
    ):
        _validate_finite(name, value)
    if flow_m3s < 0:
        raise ValueError("flow_m3s must be non-negative")
    if diameter_m <= 0:
        raise ValueError("diameter_m must be positive")
    if length_m < 0:
        raise ValueError("length_m must be non-negative")
    if roughness_c <= 0:
        raise ValueError("roughness_c must be positive")
    if flow_m3s == 0: return 0.0
    return 10.67 * length_m * (flow_m3s ** 1.852) / ((roughness_c ** 1.852) * (diameter_m ** 4.8704))


def select_optimal_diameter(flow_lps, length_m, roughness_c=130.0, min_v=0.6, max_v=2.5, min_velocity_mps=None, max_velocity_mps=None):
    if min_velocity_mps is not None: min_v = min_velocity_mps
    if max_velocity_mps is not None: max_v = max_velocity_mps
    for name, value in (
        ("flow_lps", flow_lps),
        ("length_m", length_m),
        ("roughness_c", roughness_c),
        ("min_v", min_v),
        ("max_v", max_v),
    ):
        _validate_finite(name, value)
    if flow_lps < 0:
        raise ValueError("flow_lps must be non-negative")
    if length_m < 0:
        raise ValueError("length_m must be non-negative")
    if roughness_c <= 0:
        raise ValueError("roughness_c must be positive")
    if min_v < 0:
        raise ValueError("min_v must be non-negative")
    if max_v <= 0:
        raise ValueError("max_v must be positive")
    if min_v > max_v:
        raise ValueError("min_v must be less than or equal to max_v")
    flow_m3s = flow_lps / 1000.0
    for d_mm in STANDARD_DIAMETERS_MM:
        v = flow_velocity(flow_m3s, d_mm / 1000.0)
        if v <= max_v:
            hf = head_loss_hazen_williams(flow_m3s, d_mm / 1000.0, length_m, roughness_c)
            return d_mm, v, hf
    d_m = STANDARD_DIAMETERS_MM[-1] / 1000.0
    return (STANDARD_DIAMETERS_MM[-1], flow_velocity(flow_m3s, d_m),
            head_loss_hazen_williams(flow_m3s, d_m, length_m, roughness_c))
