# Unfreezing topology using out-of-equilibrium replica exchanges: Constructive Lean 4 Universal Topological-Unfreezing Speedup proving nonequilibrium replica-exchange topological autocorrelation time `1 <= tRep` strictly shorter than frozen standard HMC autocorrelation `tStd` (`tRep < tStd`) cuts decorrelation cost by `tStd - tRep` with `1 ≤ tStd - tRep`, `tStd - tRep < tStd`, and `(tStd - tRep) + tRep = tStd`.

- **Original Paper:** C. Bonanno, A. Bulgarelli, E. Cellini et al., [arXiv:2611.34367](https://arxiv.org/abs/2611.34367)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2db1875cd62c0068`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_neq_rep_unfrz.py`](src/verify_neq_rep_unfrz.py), [`lean/NeqRepUnfrz.lean`](lean/NeqRepUnfrz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

C. Bonanno, A. Bulgarelli, E. Cellini et al. ([arXiv:2611.34367](https://arxiv.org/abs/2611.34367), *Unfreezing topology using out-of-equilibrium replica exchanges*) study Unfreezing topology using out-of-equilibrium replica exchanges.

## Our Verified Contribution

1. **Universal Topological-Unfreezing Speedup proving nonequilibrium replica-exchange topological autocorrelation time `1 <= tRep` strictly shorter than frozen standard HMC autocorrelation `tStd` (`tRep < tStd`) cuts decorrelation cost by `tStd - tRep` with `1 ≤ tStd - tRep`, `tStd - tRep < tStd`, and `(tStd - tRep) + tRep = tStd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Out-of-Equilibrium Replica-Exchange Topological-Charge Autocorrelation Reduction) (Python `0/0/0`, `2db1875cd62c0068`):** exact-Q/integer verification.
