#!/usr/bin/env python3
"""Small arithmetic helpers for physics-lab report calculations.

The script only computes statistics and uncertainty propagation. It does not
choose rounding rules, B-type uncertainty, coverage factors, or correlations
for a course. Follow the lab instructions and record any assumptions.

Examples:
    python lab_calc.py mean 1.20 1.21 1.19 1.22
    python lab_calc.py rel 0.012 0.008 0.005
    python lab_calc.py fit "0,1,2,3" "2.1,4.9,8.2,10.8"
    python lab_calc.py --selftest
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Iterable, Sequence


def mean(values: Iterable[float]) -> float:
    """Arithmetic mean; raises on an empty input."""
    data = [float(value) for value in values]
    if not data:
        raise ValueError("mean needs at least one value")
    return sum(data) / len(data)


def sample_sd(values: Iterable[float]) -> float:
    """Sample standard deviation (n - 1 denominator)."""
    data = [float(value) for value in values]
    n = len(data)
    if n < 2:
        raise ValueError("sample standard deviation needs at least two values")
    average = sum(data) / n
    variance = sum((value - average) ** 2 for value in data) / (n - 1)
    return math.sqrt(variance)


def type_a_standard_uncertainty(values: Iterable[float]) -> float:
    """s / sqrt(n) for independent repeated observations."""
    data = [float(value) for value in values]
    return sample_sd(data) / math.sqrt(len(data))


def combined_relative_uncertainty(terms: Iterable[float]) -> float:
    """Quadrature sum of independent *relative* uncertainty terms."""
    data = [float(value) for value in terms]
    if any(value < 0 for value in data):
        raise ValueError("relative uncertainty terms cannot be negative")
    return math.sqrt(sum(value * value for value in data))


def linear_fit(xs: Sequence[float], ys: Sequence[float]) -> dict[str, float | int]:
    """Unweighted least-squares fit y = intercept + slope*x.

    Standard errors are the usual OLS estimates assuming independent errors in
    y with equal variance. They are not automatically the course's reported
    uncertainty.
    """
    x = [float(value) for value in xs]
    y = [float(value) for value in ys]
    n = len(x)
    if n != len(y):
        raise ValueError("x and y must have the same length")
    if n < 3:
        raise ValueError("linear fit needs at least three points")
    x_bar = sum(x) / n
    y_bar = sum(y) / n
    sxx = sum((value - x_bar) ** 2 for value in x)
    if sxx == 0:
        raise ValueError("x values must not all be equal")
    sxy = sum((xv - x_bar) * (yv - y_bar) for xv, yv in zip(x, y))
    slope = sxy / sxx
    intercept = y_bar - slope * x_bar
    residuals = [yv - (intercept + slope * xv) for xv, yv in zip(x, y)]
    sse = sum(value * value for value in residuals)
    sst = sum((yv - y_bar) ** 2 for yv in y)
    residual_sd = math.sqrt(sse / (n - 2))
    return {
        "n": n,
        "slope": slope,
        "intercept": intercept,
        "r_squared": 1.0 - sse / sst if sst else 1.0,
        "slope_standard_error": residual_sd / math.sqrt(sxx),
        "intercept_standard_error": residual_sd
        * math.sqrt(1.0 / n + x_bar * x_bar / sxx),
        "residual_sd": residual_sd,
    }


def _csv_floats(text: str) -> list[float]:
    return [float(part.strip()) for part in text.split(",") if part.strip()]


def _selftest() -> None:
    assert abs(mean([1, 2, 3]) - 2.0) < 1e-12
    assert abs(sample_sd([1, 2, 3]) - 1.0) < 1e-12
    assert abs(type_a_standard_uncertainty([1, 2, 3]) - 1 / math.sqrt(3)) < 1e-12
    assert abs(combined_relative_uncertainty([0.03, 0.04]) - 0.05) < 1e-12
    exact = linear_fit([0, 1, 2, 3], [2, 5, 8, 11])
    assert abs(float(exact["slope"]) - 3.0) < 1e-12
    assert abs(float(exact["intercept"]) - 2.0) < 1e-12
    assert abs(float(exact["r_squared"]) - 1.0) < 1e-12
    noisy = linear_fit([0, 1, 2, 3], [2.1, 4.9, 8.2, 10.8])
    assert 2.8 < float(noisy["slope"]) < 3.1
    assert float(noisy["slope_standard_error"]) > 0
    print("selftest: OK")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true", help="run internal checks")
    subparsers = parser.add_subparsers(dest="command")

    mean_parser = subparsers.add_parser("mean", help="mean, sample SD, A-type uncertainty")
    mean_parser.add_argument("values", nargs="+", type=float)
    mean_parser.add_argument("--json", action="store_true")

    rel_parser = subparsers.add_parser("rel", help="quadrature sum of relative uncertainties")
    rel_parser.add_argument("terms", nargs="+", type=float)

    fit_parser = subparsers.add_parser("fit", help="unweighted linear least-squares fit")
    fit_parser.add_argument("xs", help="comma-separated x values")
    fit_parser.add_argument("ys", help="comma-separated y values")
    fit_parser.add_argument("--json", action="store_true")

    args = parser.parse_args()
    if args.selftest:
        _selftest()
        return 0
    if args.command == "mean":
        values = args.values
        result = {
            "n": len(values),
            "mean": mean(values),
            "sample_sd": sample_sd(values),
            "type_a_standard_uncertainty": type_a_standard_uncertainty(values),
        }
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            print(f"n = {result['n']}")
            print(f"mean = {result['mean']:.12g}")
            print(f"sample_sd (n-1) = {result['sample_sd']:.12g}")
            print(f"A-type standard uncertainty s/sqrt(n) = {result['type_a_standard_uncertainty']:.12g}")
        return 0
    if args.command == "rel":
        print(f"combined_relative_uncertainty = {combined_relative_uncertainty(args.terms):.12g}")
        return 0
    if args.command == "fit":
        xs = _csv_floats(args.xs)
        ys = _csv_floats(args.ys)
        result = linear_fit(xs, ys)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        else:
            for key, value in result.items():
                print(f"{key} = {value:.12g}" if isinstance(value, float) else f"{key} = {value}")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
