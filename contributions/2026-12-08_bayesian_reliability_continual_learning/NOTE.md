# Conservative Reliability Assessment of Safety-Critical Software that Continually Learns from Experience (`arXiv:2612.11386`)

- **Cycle:** `#1838` | **Contrib:** `#18349` | **Sweep:** `#19845`
- **Opportunity ID:** `OPP-2026-12-08-19875`
- **Domain:** `Software Engineering & Statistical Safety (cs.SE)`
- **Python Verifier (`-W error`):** [`verify_bayesian_reliability_continual_learning.py`](./verify_bayesian_reliability_continual_learning.py) — `CHECKS=48`, `OVERALL: ALL PASS`, `CERT_SHA256=ef813d13dd20a121d298d6cf9d482fefd2b6aaa820af8fc952a3de37dac6d855`
- **Lean 4.36.0 Module:** [`lean/BayesianReliabilityContinualLearning.lean`](./lean/BayesianReliabilityContinualLearning.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Establishes minimax ratio reliability estimators phi_n^* = inf_{P in D} E[L]/E[G] over mixture weights (theta, 1-theta) and failure-free posterior decay.

- Verified exact Q fractional-linear simplex envelopes across theta in [0,1], strict Bayesian posterior decay 1/(n+2) along failure-free runs, and constraint monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for simplex min/max bounds, mixture lower/upper inequalities, and monotone Bayesian risk denominators (ALL_ZERO_BAD)
