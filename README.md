# compostratio

Calculate a weighted carbon-to-nitrogen ratio from ingredient masses and material ratios.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green) ![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

<p align="center"><img src="assets/activity.svg" alt="compost mix ratio estimator" width="520"></p>

## Quick start

```bash
python3 main.py
```

Example with explicit inputs:

```bash
python3 main.py --carbon-mass 12 --carbon-ratio 60 --nitrogen-mass 8 --nitrogen-ratio 2
```

The program prints structured JSON and validates inputs. No API key, network connection, or third-party package is needed.

## Self-test

```bash
python3 main.py --self-test
```

## Notes

This is an estimate based on a simplified model. Confirm relevant standards, material specifications and site conditions before using results in real projects.

## Contributing

Issues and focused pull requests are welcome. Keep the tool dependency-free and add a reproducible self-test for behavior changes.
