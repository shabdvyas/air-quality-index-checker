"""Air Quality Index (AQI) Checker - compute AQI from pollutant readings.

Uses the US EPA breakpoint tables for PM2.5, PM10 and O3. The overall AQI
is the highest sub-index. No API, no internet needed.
"""

# (concentration low, concentration high, AQI low, AQI high)
BREAKPOINTS = {
    "PM2.5": [(0.0, 12.0, 0, 50), (12.1, 35.4, 51, 100),
              (35.5, 55.4, 101, 150), (55.5, 150.4, 151, 200),
              (150.5, 250.4, 201, 300), (250.5, 500.4, 301, 500)],
    "PM10": [(0, 54, 0, 50), (55, 154, 51, 100), (155, 254, 101, 150),
             (255, 354, 151, 200), (355, 424, 201, 300),
             (425, 604, 301, 500)],
    "O3 (ppm)": [(0.000, 0.054, 0, 50), (0.055, 0.070, 51, 100),
                 (0.071, 0.085, 101, 150), (0.086, 0.105, 151, 200),
                 (0.106, 0.200, 201, 300)],
}

CATEGORIES = [
    (0, 50, "Good", "Air quality is satisfactory."),
    (51, 100, "Moderate", "Acceptable; unusually sensitive people take care."),
    (101, 150, "Unhealthy for Sensitive Groups",
     "Sensitive groups may feel effects."),
    (151, 200, "Unhealthy", "Everyone may feel health effects."),
    (201, 300, "Very Unhealthy", "Health alert: risk for everyone."),
    (301, 500, "Hazardous", "Emergency conditions."),
]


def sub_index(pollutant, conc):
    for c_lo, c_hi, i_lo, i_hi in BREAKPOINTS[pollutant]:
        if c_lo <= conc <= c_hi:
            return round((i_hi - i_lo) / (c_hi - c_lo) * (conc - c_lo) + i_lo)
    return 500 if conc > BREAKPOINTS[pollutant][-1][1] else 0


def category(aqi):
    for lo, hi, name, advice in CATEGORIES:
        if lo <= aqi <= hi:
            return name, advice
    return "Hazardous", "Emergency conditions."


def report(readings):
    print(f"{'Pollutant':<12}{'Value':>10}{'AQI':>8}")
    print("-" * 32)
    results = {}
    for name, value in readings.items():
        aqi = sub_index(name, value)
        results[name] = aqi
        print(f"{name:<12}{value:>10}{aqi:>8}")
    overall = max(results.values())
    name, advice = category(overall)
    driver = max(results, key=results.get)
    print("-" * 32)
    print(f"Overall AQI: {overall} - {name} (driven by {driver})")
    print(f"Advice: {advice}")
    return overall


def demo():
    print("Air Quality Index Checker (demo)")
    print("-" * 40)
    print("Sample readings - a smoggy winter morning in Delhi:")
    report({"PM2.5": 132.0, "PM10": 210, "O3 (ppm)": 0.062})


def main():
    print("=== Air Quality Index Checker ===")
    print("Enter pollutant readings (blank = skip that pollutant).")
    readings = {}
    for name, unit in [("PM2.5", "ug/m3"), ("PM10", "ug/m3"),
                       ("O3 (ppm)", "ppm")]:
        raw = input(f"{name} ({unit}): ").strip()
        if raw:
            try:
                readings[name] = float(raw)
            except ValueError:
                print(f"  Skipping {name}: not a number.")
    if not readings:
        print("No readings entered.")
        return
    print()
    report(readings)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
