## Robustness of Self-Play RL Agents in Driving Simulators

This subpackage is a small but serious research effort inspired by the EMERGE Lab's work
on self-play reinforcement learning for autonomous driving (e.g., Nocturne, GPUDrive,
\"Robust Autonomy Emerges from Self-Play\").

**Research question (initial phase)**  
How do self-play policies for multi-agent driving behave under rare, human-like
perturbations (e.g., delayed braking, noisy steering), and how quickly do collision and
failure rates degrade as perturbation frequency and magnitude increase?

### End-to-end workflow

At a high level, the research loop is:

1. **Design an experiment**: write or edit a YAML config in `experiments/`.
2. **Run the experiment**: use `experiments/run_experiment.py` to generate CSV logs.
3. **Analyze results**: use `analysis/analysis_template.py` (or a notebook) to aggregate
   metrics and compute robustness statistics.
4. **Write up findings**: add figures and text to `report/robust_selfplay_note.tex`.
5. **Log decisions**: record what you did and learned in `research_log.md`.

Every figure in the report should point back to:

- one or more config files in `experiments/`, and
- one or more CSVs produced by `run_experiment.py`.

### Short-term objectives (24–48 hours of work)

- Set up a driving simulator from the EMERGE ecosystem (Nocturne or GPUDrive) and run a
  provided baseline policy.
- Implement simple, parameterized perturbation models for non-ego agents (e.g., delayed
  action, additive control noise, occasional over-aggressive lane changes).
- Run controlled sweeps over perturbation parameters and log collision rate, near-miss
  rate, and episode success metrics.
- Produce 1–2 clean plots summarizing robustness as a function of perturbation strength
  and frequency.
- Draft a 2–3 page LaTeX note in `report/robust_selfplay_note.tex` documenting the
  experimental setup, results, limitations, and follow-up directions.

### Medium-term extensions

- Design simple curricula or adversarial self-play variants that specifically train on
  rare-but-critical perturbations and evaluate whether robustness improves.
- Introduce basic risk-sensitive objectives (e.g., CVaR-style penalties on high-cost
  outcomes) and study their impact on safety vs.\ performance trade-offs.
- Transfer reliability and calibration ideas from medical imaging (e.g., calibration
  curves, coverage metrics) to collision and failure probabilities in RL.

### Repository structure (research-focused)

- `experiments/` – configuration files and scripts for running perturbation studies.
  - `example_config.yaml` – minimal example of a single robustness configuration.
  - `run_experiment.py` – CLI and library entry point for running experiments.
- `analysis/` – scripts (or notebooks) for aggregating logs and generating plots.
  - `analysis_template.py` – simple CLI that loads CSVs and prints summary statistics.
- `report/` – LaTeX white paper / technical note.
  - `robust_selfplay_note.tex` – outline for the stress-testing write-up.
- `research_log.md` – dated log of design decisions, experiments, and open questions.
- `claude_agents.md` – prompt templates for LLM-based helpers (literature, design, code).

This subrepo is designed to be transparent and reproducible: every figure in the report
should correspond to a specific configuration and logged run in `experiments/`.

