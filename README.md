# Water Network Optimizer

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Python toolkit for sizing pressurized water pipes and calculating frictional head loss with the Hazen-Williams equation.

Developer: Alireza Sani · [alirezafazeli@live.com](mailto:alirezafazeli@live.com)

## Features

- Hazen-Williams head loss and velocity for each pipe
- Discrete diameter selection with velocity checks, 0.6 m/s to 2.5 m/s by default
- CSV export of the sizing schedule
- A command-line entry point and an importable package

## Formulation

Frictional head loss in SI units:

```text
h_f = 10.67 * L * Q^1.852 / (C^1.852 * D^4.87)
```

- `h_f` is head loss in metres
- `L` is pipe length in metres
- `Q` is discharge in cubic metres per second
- `C` is the Hazen-Williams coefficient
- `D` is the internal diameter in metres

## Setup

```bash
git clone https://github.com/fazeli1977-dot/water-network-optimizer.git
cd water-network-optimizer
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

On Windows PowerShell, activate the environment with `.\.venv\Scripts\Activate.ps1`.

## Run

```bash
python -m water_network_optimizer examples/sample_network.json --csv outputs/sizing_results.csv
```

`--min-v` and `--max-v` change the allowable velocity band. The command prints total network length and total head loss, and writes the sizing table to the CSV path, creating parent directories if needed.

For the included example, the CSV starts with:

```csv
Pipe ID,Design Flow (L/s),Optimal Diameter (mm),Velocity (m/s),Head Loss (m),Unit Loss (m/km),Status
P-101,45.0,200.0,1.432,4.746,10.548,OK
P-102,30.0,125.0,2.445,15.716,49.111,OK
```

### Input format

The JSON input contains a `pipes` array. Each pipe requires an `id`, `length_m` in metres and `design_flow_lps` in litres per second. `from_node` and `to_node` are optional labels; `roughness_c` defaults to 130.

```json
{
  "pipes": [
    {
      "id": "P-101",
      "from_node": "Pump",
      "to_node": "J-1",
      "length_m": 450,
      "design_flow_lps": 45,
      "roughness_c": 130
    }
  ]
}
```

### Python API

```python
from water_network_optimizer.models import PipeSegment
from water_network_optimizer.optimizer import optimize_network

pipe = PipeSegment(
    id="P-101", from_node="Pump", to_node="J-1",
    length_m=450, design_flow_lps=45, roughness_c=130,
)
result = optimize_network([pipe]).results[0]
print(result.diameter_mm, result.velocity_mps, result.head_loss_m)
# 200.0 1.432 4.746
```

## Scope & Engineering Assumptions

- **Steady-State Hazen-Williams Sizing:** Selects the smallest listed diameter that meets the maximum velocity, then reports whether velocity falls below or above the target band (`0.6-2.5 m/s` by default). If no listed diameter meets the maximum, the largest is reported with a high-velocity warning.
- **Not a Full Looped Solver:** Intended for preliminary pipe sizing and head-loss screening on defined pipe segments/flows, rather than full looped-network pressure balancing (e.g., EPANET) or transient/water-hammer analysis.
- **Network total:** Total head loss is the sum across all listed segments, including branches. It is not necessarily the loss along a single flow path or the required pump head.
- **Minor Losses & Fittings:** Local/fitting losses and elevation/pump-curve hydraulics are outside the current scope unless accounted for externally.

## Tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

## Project structure

```text
src/water_network_optimizer/
├── hydraulics.py
├── optimizer.py
├── io.py
└── cli.py
examples/sample_network.json
tests/
```

## Related work

- [water-sampling-app](https://github.com/fazeli1977-dot/water-sampling-app)
- [ClimateLens](https://github.com/fazeli1977-dot/ClimateLens)
- [SAR-MotionLens](https://github.com/fazeli1977-dot/SAR-MotionLens)

## Collaboration and support

For consulting, collaboration, or support options, see [Collaboration & Support](https://github.com/fazeli1977-dot/fazeli1977-dot/blob/main/SUPPORT.md).

## License

MIT License. See [LICENSE](LICENSE).

## Author

Alireza Sani — [fazeli1977-dot](https://github.com/fazeli1977-dot)

