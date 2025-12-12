"""
Minimal experiment harness for robustness studies on self-play RL agents in driving
simulators (e.g., Nocturne or GPUDrive).

This module is deliberately lightweight: it is a scaffold for well-logged experiments,
not a full training framework. The goal is to make it trivial to:

- specify environment, policy, and perturbation parameters in a single config file;
- run multiple seeded episodes per configuration;
- log episode-level metrics (collisions, near-misses, returns, etc.) to a CSV file;
- be reproducible enough that every figure in the report can be regenerated.

Typical command-line usage (from the repo root):

    python -m emerge_rl_robustness.experiments.run_experiment \\
        --config emerge_rl_robustness/experiments/example_config.yaml \\
        --output-dir outputs/baseline
"""

from __future__ import annotations

import argparse
import csv
import dataclasses
import json
import time
from pathlib import Path
from typing import Any, Dict, Optional


@dataclasses.dataclass
class PerturbationConfig:
    """Configuration for human-like perturbations to non-ego agents."""

    delay_prob: float = 0.0  # probability of delayed action
    delay_steps: int = 0
    control_noise_std: float = 0.0  # e.g., Gaussian noise on steering/throttle
    aggressive_lane_change_prob: float = 0.0


@dataclasses.dataclass
class ExperimentConfig:
    """Top-level experiment configuration."""

    env_name: str
    policy_path: str  # path to pretrained policy or checkpoint
    num_episodes: int = 50
    max_steps: int = 1000
    seed: int = 0
    perturbation: PerturbationConfig = dataclasses.field(
        default_factory=PerturbationConfig
    )


def load_config(path: Path) -> ExperimentConfig:
    """Load an ExperimentConfig from a JSON or YAML file."""
    import yaml  # type: ignore[import]

    with path.open("r") as f:
        raw: Dict[str, Any] = (
            json.load(f) if path.suffix.lower() == ".json" else yaml.safe_load(f)
        )

    pert = raw.get("perturbation", {}) or {}
    perturbation = PerturbationConfig(**pert)

    return ExperimentConfig(
        env_name=raw["env_name"],
        policy_path=raw["policy_path"],
        num_episodes=raw.get("num_episodes", 50),
        max_steps=raw.get("max_steps", 1000),
        seed=raw.get("seed", 0),
        perturbation=perturbation,
    )


def apply_perturbations(raw_action: Any, cfg: PerturbationConfig, step: int) -> Any:
    """Apply simple, human-like perturbations to a non-ego agent action.

    This function is intentionally placeholder-style: you will need to adapt it
    to the specific action space of Nocturne or GPUDrive.
    """
    # TODO: implement environment-specific perturbations (e.g., delayed braking,
    # steering noise, occasional aggressive lane changes).
    return raw_action


def run_episode(env: Any, policy: Any, cfg: ExperimentConfig, episode_idx: int) -> Dict[str, Any]:
    """Run a single episode and collect metrics.

    This will need to be wired to the actual simulator API; for now we keep it
    abstract and focus on the structure of logging.
    """
    # Pseudo-code; replace with real interaction logic.
    collided = False
    near_miss_count = 0
    total_reward = 0.0
    steps = 0

    # Example loop skeleton:
    # obs = env.reset(seed=cfg.seed + episode_idx)
    # for t in range(cfg.max_steps):
    #     action = policy.act(obs)
    #     action = apply_perturbations(action, cfg.perturbation, t)
    #     obs, reward, done, info = env.step(action)
    #     total_reward += reward
    #     steps = t + 1
    #     collided |= bool(info.get("collision", False))
    #     near_miss_count += int(info.get("near_miss", 0))
    #     if done:
    #         break

    return {
        "episode": episode_idx,
        "collided": int(collided),
        "near_misses": near_miss_count,
        "total_reward": total_reward,
        "steps": steps,
    }


def run_experiment(cfg: ExperimentConfig, output_dir: Path) -> Path:
    """Run all episodes for a given configuration and write a CSV of metrics."""
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    out_path = output_dir / f"results_{timestamp}.csv"

    # TODO: instantiate actual environment and policy here.
    env = None
    policy = None

    fieldnames = ["episode", "collided", "near_misses", "total_reward", "steps"]

    with out_path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for ep in range(cfg.num_episodes):
            metrics = run_episode(env, policy, cfg, ep)
            writer.writerow(metrics)

    return out_path


def parse_args(argv: Optional[list[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run robustness experiments for self-play RL agents."
    )
    parser.add_argument(
        "--config",
        type=str,
        required=True,
        help="Path to experiment configuration file (YAML or JSON).",
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="outputs",
        help="Directory to store CSV results.",
    )
    return parser.parse_args(argv)


def main(argv: Optional[list[str]] = None) -> None:
    """CLI entry point for running a single experiment configuration."""
    args = parse_args(argv)
    cfg = load_config(Path(args.config))
    out_dir = Path(args.output_dir)
    out_path = run_experiment(cfg, out_dir)
    print(f"Saved results to {out_path}")


if __name__ == "__main__":
    main()

