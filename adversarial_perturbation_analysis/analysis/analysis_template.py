"""
Basic analysis script for robustness experiments.

Given one or more CSV files produced by `experiments/run_experiment.py`, this script:

- aggregates episode-level metrics;
- computes summary statistics (means, standard deviations);
- computes simple risk-sensitive quantities like a CVaR-style statistic over returns;
- prints a text summary and can be extended to generate plots.

Example usage (from repo root):

    python -m emerge_rl_robustness.analysis.analysis_template outputs/baseline/*.csv
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd


def cvar(values: np.ndarray, alpha: float = 0.05) -> float:
    """Compute a simple CVaR-style risk measure over an array of returns.

    Here we assume lower values are worse (e.g., negative reward or high cost).
    """
    if values.size == 0:
        return float("nan")
    q = np.quantile(values, alpha)
    tail = values[values <= q]
    return float(tail.mean()) if tail.size > 0 else float(q)


def load_results(paths: List[Path]) -> pd.DataFrame:
    frames = []
    for p in paths:
        df = pd.read_csv(p)
        df["source"] = p.name
        frames.append(df)
    return pd.concat(frames, ignore_index=True)


def summarize(df: pd.DataFrame) -> None:
    print("Number of episodes:", len(df))
    for col in ["collided", "near_misses", "total_reward", "steps"]:
        if col not in df.columns:
            continue
        vals = df[col].to_numpy()
        print(f"{col}: mean={vals.mean():.3f}, std={vals.std():.3f}")
        if col == "total_reward":
            print(f"{col} CVaR@5% (lower tail) = {cvar(vals, 0.05):.3f}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Analyze robustness experiment results."
    )
    parser.add_argument(
        "csv_paths",
        type=str,
        nargs="+",
        help="One or more CSV result files from experiments.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    paths = [Path(p) for p in args.csv_paths]
    df = load_results(paths)
    summarize(df)


if __name__ == "__main__":
    main()

