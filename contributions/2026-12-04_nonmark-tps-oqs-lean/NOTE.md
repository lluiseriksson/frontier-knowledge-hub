# Transition Path Sampling for Rare Events in Non-Markovian Open Quantum Systems: Constructive Lean 4 Universal Trajectory-Ensemble Partition proving partitioning `tot` non-Markovian quantum trajectories into reactive rare-event transition paths `1 <= nRar` and typical non-reactive trajectories `nTyp` (`nRar + nTyp = tot`) satisfies `nTyp < tot` and `tot - nRar = nTyp`.

- **Original Paper:** Ritesh Pant, Kai Müller, Tarun Gera et al., [arXiv:2611.34883](https://arxiv.org/abs/2611.34883)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0313f8794a311d85`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_nonmark_tps_oqs.py`](src/verify_nonmark_tps_oqs.py), [`lean/NonmarkTpsOqs.lean`](lean/NonmarkTpsOqs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ritesh Pant, Kai Müller, Tarun Gera et al. ([arXiv:2611.34883](https://arxiv.org/abs/2611.34883), *Transition Path Sampling for Rare Events in Non-Markovian Open Quantum Systems*) study Transition Path Sampling for Rare Events in Non-Markovian Open Quantum Systems.

## Our Verified Contribution

1. **Universal Trajectory-Ensemble Partition proving partitioning `tot` non-Markovian quantum trajectories into reactive rare-event transition paths `1 <= nRar` and typical non-reactive trajectories `nTyp` (`nRar + nTyp = tot`) satisfies `nTyp < tot` and `tot - nRar = nTyp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Markovian Open-Quantum-System Transition-Path-Sampling Rare-Event Split) (Python `0/0/0`, `0313f8794a311d85`):** exact-Q/integer verification.
