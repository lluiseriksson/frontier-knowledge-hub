# Two-Group Composite Higgs Mixed Anomalies: Constructive Lean 4 Linearity, Vector-Like Cancellation, Anomaly-Free Determinant & SU(N) Dynkin Sum Rules

- **Original Paper:** Mohamed M. Anber, Yi Chen & Da Liu, [arXiv:2612.01929](https://arxiv.org/abs/2612.01929)
- **Date (UTC):** 2026-12-03T01:47:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`99da39a07162835e`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Files:** [`src/verify_two_group_anomalies.py`](src/verify_two_group_anomalies.py), [`lean/TwoGroupAnomalies.lean`](lean/TwoGroupAnomalies.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mohamed M. Anber, Yi Chen, and Da Liu ([arXiv:2612.01929](https://arxiv.org/abs/2612.01929)) analyze mixed `[G_i]^2 U(1)_C` anomalies `κ_i = ∑ q_C ind_i` in two-group composite Higgs gauge theories and their `SU(N)` representation Dynkin indices.

## Our Verified Contribution

1. **Mixed-Anomaly Additivity, Vector-Like Cancellation, Anomaly-Free Determinant & `SU(N)` Dynkin Sum Rules (Lean 4 `4/4`, `0 Classical.choice`):** Proves constructively for arbitrary Weyl multiplet spectra `L : List Multiplet`: (a) spectrum additivity and degree-1 charge homogeneity; (b) exact vector-like pair `(q, ind1, ind2) + (-q, ind1, ind2)` cancellation; (c) canonical `G_1`-anomaly-free combination `Q_free = κ_{21} Q_1 - κ_{11} Q_2` satisfies `κ_1(Q_free) = 0` and `κ_2(Q_free) = κ_{21} κ_{12} - κ_{11} κ_{22}` identically; and (d) exact `SU(N)` doubled Dynkin index tensor rules `2T(Sym^2) + 2T(Alt^2) = 2T(Adj) = 2N (2T(Fund))` and `2T(Sym^2) - 2T(Alt^2) = 4` for all `N : Int`.
2. **30-Check `SU(N)` (`N=2..15`) & Mixed-Anomaly Audit (Python `0/0/0`):** Audits 14 `SU(N)` Dynkin tensor checks and 16 mixed-anomaly linearity, vector-like, and anomaly-free combination certificates.
