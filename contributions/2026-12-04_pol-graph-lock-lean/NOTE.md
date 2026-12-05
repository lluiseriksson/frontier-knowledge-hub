# Causal Speed Limit, Self-Coherence and Locking Time of a Polariton Graph Simulator: Constructive Lean 4 Universal Causal Light-Cone Locking Bound proving global phase-locking time `diam * tHop < tLock` exceeds ballistic graph-diameter propagation time by strictly positive local relaxation time `1 <= tLock - diam * tHop` with exact sum `diam * tHop + (tLock - diam * tHop) = tLock`.

- **Original Paper:** D. Aristov, A. Alexandrov, P. G. Lagoudakis, [arXiv:2612.05863](https://arxiv.org/abs/2612.05863)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`44ea90dd2667c6c7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pol_graph_lock.py`](src/verify_pol_graph_lock.py), [`lean/PolGraphLock.lean`](lean/PolGraphLock.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

D. Aristov, A. Alexandrov, P. G. Lagoudakis ([arXiv:2612.05863](https://arxiv.org/abs/2612.05863), *Causal Speed Limit, Self-Coherence and Locking Time of a Polariton Graph Simulator*) study Causal Speed Limit, Self-Coherence and Locking Time of a Polariton Graph Simulator.

## Our Verified Contribution

1. **Universal Causal Light-Cone Locking Bound proving global phase-locking time `diam * tHop < tLock` exceeds ballistic graph-diameter propagation time by strictly positive local relaxation time `1 <= tLock - diam * tHop` with exact sum `diam * tHop + (tLock - diam * tHop) = tLock`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polariton Graph Simulator Causal Speed-Limit Locking Bound) (Python `0/0/0`, `44ea90dd2667c6c7`):** exact-Q/integer verification.
