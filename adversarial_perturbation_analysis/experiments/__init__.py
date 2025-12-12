"""
Experiment harness for robustness studies.

Typical usage from the command line (run from repo root):

    python -m emerge_rl_robustness.experiments.run_experiment \\
        --config emerge_rl_robustness/experiments/example_config.yaml \\
        --output-dir outputs/baseline

The same `run_experiment` function can also be imported and called
directly from Python for programmatic sweeps.
"""


