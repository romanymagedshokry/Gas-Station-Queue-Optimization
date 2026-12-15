# Sample Service-Time Dataset

This folder contains a reproducible **synthetic** sample of vehicle fueling service durations for the Gas Station Queue Optimization Simulator.

## Files

- `service_times.csv`: 100 generated service-time observations, in minutes.
- `generate_sample_service_times.py`: standalone generator for recreating the CSV.

## Distribution and parameters

The service-time model uses a triangular distribution:

- Minimum (a): 2.0 minutes
- Most likely value (mode): 3.5 minutes
- Maximum (b): 6.0 minutes
- Seed: 42
- Number of samples in the committed CSV: 100

The theoretical mean is:

`(2.0 + 3.5 + 6.0) / 3 = 3.8333 minutes`

## Regenerate the sample

From the repository root, run:

```bash
python sample_service_time/generate_sample_service_times.py
```

Optional arguments:

```bash
python sample_service_time/generate_sample_service_times.py --count 500 --seed 42 --output sample_service_time/service_times.csv
```

The generator uses a fixed-seed pseudo-random sequence and inverse-transform sampling, so the same seed and parameters reproduce the same values.

## Important note

These are simulated sample values, not measurements collected from a real gas station. The production simulation continues to generate service durations through `simulation/service_model.py`; this folder provides a transparent sample dataset for inspection, demonstration, and analysis.
