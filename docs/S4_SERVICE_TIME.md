# S4 — Service-Time Model

## Purpose

S4 generates the time required to fuel each vehicle. All service-time values are
measured in **minutes**. The implementation is in
`simulation/service_model.py` and has no dependency on Flask or the frontend.

## Distribution and parameters

The model uses a Triangular distribution with three inputs:

- **Minimum (a):** shortest possible fueling duration.
- **Mode (c):** most likely fueling duration; the peak of the distribution.
- **Maximum (b):** longest possible fueling duration.

The required ordering is `0 <= minimum <= mode <= maximum`, and maximum
must be greater than zero because a service event must have a positive duration.
Non-finite values, booleans, invalid ordering, and invalid seeds are rejected.

The Triangular distribution is suitable when measured historical data is limited
but domain experts can estimate a plausible minimum, most likely value, and
maximum. It is bounded, easy to explain, and explicitly represents the most
likely value. It is an assumption-based model, not a claim that all stations
have exactly this service-time pattern.

## API

One sample (the task-sheet interface):

```python
from simulation.service_model import sample_service_time

duration = sample_service_time(2.0, 3.5, 6.0, seed=42)
```

For multiple cars, reuse one model instance so each call advances the same
random stream:

```python
from simulation.service_model import ServiceTimeModel

model = ServiceTimeModel(2.0, 3.5, 6.0, seed=42)
service_times = model.sample_many(1000)
```

The model also exposes `theoretical_mean` and `theoretical_variance`.
The theoretical mean is `(minimum + mode + maximum) / 3`.

## Integration with S2

The S2 simulation engine already creates one `ServiceTimeModel` per
replication and samples one service requirement per arriving car. This keeps
service requirements reproducible and consistent when pump scenarios are
compared. The task-sheet helper `sample_service_time(...)` is also exported
from the `simulation` package for direct use.

## Sample validation

Run the S4 tests from the repository root:

```bash
python -m pytest -q tests/test_service.py
```

The tests verify invalid inputs, zero minimum with positive maximum, bounded
samples, reproducibility, the degenerate equal-parameter case, and agreement
between the empirical sample mean and the theoretical mean over 5,000 samples.
