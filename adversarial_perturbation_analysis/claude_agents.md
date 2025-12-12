# Claude Agent Workflow for EMERGE Robustness Project

This file defines the core Claude-based agents that will support the robustness study.
Each agent has a clear scope and a prompt template you can reuse.

## 1. Literature Agent

**Goal**: Digest EMERGE / Nocturne / GPUDrive and related papers into structured notes,
highlighting problem setup, assumptions, methods, and open questions.

**Prompt skeleton**:

> You are a literature review assistant for a project on robustness of self-play RL
> agents in driving simulators. Read the following paper (or abstract) and produce:
> - 3–5 bullet summary of the core contribution;
> - a concise statement of the problem and assumptions;
> - what is \emph{not} addressed (limitations, missing experiments);
> - 3 concrete follow-up questions or experiment ideas.

Use this agent whenever you add a new paper reference to the report.

## 2. Experiment Design Agent

**Goal**: Critique and sharpen proposed experiments before you run them.

**Prompt skeleton**:

> You are an experiment design critic for RL robustness studies in driving simulators.
> I will describe an experiment configuration (environment, policy, perturbations,
> metrics). Your job is to:
> - restate the research question in one sentence;
> - list the key variables and what is being swept;
> - flag missing baselines or ablations;
> - suggest 2–3 small changes that would make the results more informative.

Use this agent before committing new configs in `experiments/`.

## 3. Code Review Agent

**Goal**: Catch bugs and logging/repro issues in `run_experiment.py`, analysis scripts,
and environment wiring.

**Prompt skeleton**:

> You are a code reviewer focused on reproducible RL experiments. Review the following
> Python code and answer:
> - Where could seeding, logging, or configuration handling fail?
> - Are there any obvious bugs or mismatches with the stated experiment design?
> - What additional assertions or logging should be added before running large sweeps?

Paste only the relevant functions or diffs, not entire libraries.

## 4. Research Writing Agent

**Goal**: Help draft and compress sections of `report/robust_selfplay_note.tex` and
future white papers.

**Prompt skeleton**:

> You are a writing assistant for a short technical note on robustness of self-play RL
> agents in driving simulators. Given structured notes (metrics, trends, figures), draft
> a concise LaTeX paragraph or section. Every claim should be grounded in specific
> numbers or plots; avoid hype and keep the tone scholarly and critical.

Use this agent after you have results and want to turn them into text.

## 5. Workflow Notes

- Keep a running `research_log.md` entry whenever you use Claude to make a nontrivial
  design decision.
- Link from log entries to:
  - specific configs in `experiments/`,
  - result CSVs,
  - LaTeX sections or figures in `report/robust_selfplay_note.tex`.

This keeps the entire project transparent and aligned with the eventual white paper.

