# Air Quality Index Checker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Compute the US EPA Air Quality Index from PM2.5, PM10 and ozone readings.

## Features

- EPA breakpoint tables for PM2.5, PM10 and O3
- Overall AQI is the highest sub-index, with the driving pollutant shown
- Health category + plain-English advice for every AQI band
- Works with any subset of the three pollutants
- Built-in demo with a smoggy-morning sample

## How to Run

```bash
python3 air_quality_index_checker.py
```

Try the built-in demo (no input needed):

```bash
python3 air_quality_index_checker.py --demo
```

## Example Output

```
Sample readings - a smoggy winter morning in Delhi:
Pollutant        Value     AQI
--------------------------------
PM2.5            132.0     190
PM10               210     135
O3 (ppm)         0.062      73
--------------------------------
Overall AQI: 190 - Unhealthy (driven by PM2.5)
Advice: Everyone may feel health effects.
```

## Author

**Shabd Vyas** — Junior AI Engineer

- Portfolio: [shabdvyas.in](https://shabdvyas.in)
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
