# The kappa*rho^2 = 1 Planted Z_2 Detection Threshold: Constructive Lean 4 Zero-Axiom [] C_4 Spin-Marginalization Kernel, Bipartite Even-Edge Eulerian Law & Geometric-Series Wall

- **Original Paper:** Mingda Wan & Liuming Xu, [arXiv:2612.04105](https://arxiv.org/abs/2612.04105)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bfbb5c5e774af5f0`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kappa_rho2_eulerian_threshold.py`](src/verify_kappa_rho2_eulerian_threshold.py), [`lean/KappaRho2EulerianThreshold.lean`](lean/KappaRho2EulerianThreshold.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingda Wan and Liuming Xu ([arXiv:2612.04105](https://arxiv.org/abs/2612.04105), *The `kappa*rho^2 = 1` Threshold: Noise Breaks the Birthday Scale*) analyze planted `Z_2` vertex-label detection on a union of `K` random bipartite matchings, showing that marginalizing hidden spins enforces a mod-2 Eulerian conservation law yielding the sharp threshold `kappa * rho^2 = 1`.

## Our Verified Contribution

1. **Zero-Axiom `[]` `C_4` Spin-Marginalization Kernel, Universal Bipartite Even-Edge Eulerian Parity & Geometric-Series Threshold Wall (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exhaustive 16-configuration `Z_2` spin-marginalization kernel on `C_4` across all sign-product classes, proving all 14 non-Eulerian edge subsets cancel identically to `0`; (b) universal bipartite Eulerian parity theorem: every Eulerian subgraph of a bipartite multigraph has EVEN edge count (`sumNat leftDegs % 2 = 0`); and (c) universal geometric-series threshold identity `(1 - x)*S(x, m) = 1 - x^m` and divergence floor `S(x, m) >= m` for all `x >= 1` (`kappa * rho^2 >= 1` wall!).
2. **Exact Multi-Matching `Z_2` Marginalization, Cycle-Space `2^{|E|-|V|+c}` & Exact `chi^2` Second-Moment Audit (Python `0/0/0`):** Exhaustively verifies spin marginalization, cycle-space cardinality `2^{|E|-|V|+c}`, even parity, and exact second-moment `E_0[(dP/dQ)^2] == sum_{H Eulerian} rho^{2|H|}` on `C_4`, `3`-matching multigraphs, `C_6`, and `K_{2,3}`.
