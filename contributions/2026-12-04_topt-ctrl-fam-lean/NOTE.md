# Continuous family of time-optimal control protocols for various constraints: Constructive Lean 4 Universal Time-Optimal Duration Reduction proving achieving target state transfer in `1 <= tOpt` below baseline adiabatic duration `tBase` (`tOpt < tBase`) saves `tBase - tOpt` time with `1 ≤ tBase - tOpt`, `tBase - tOpt < tBase`, and `(tBase - tOpt) + tOpt = tBase`.

- **Original Paper:** Maxim S. Shamsutdinov, Ekaterina S. Lebedeva, Andrei A. Stepanenko et al., [arXiv:2611.41638](https://arxiv.org/abs/2611.41638)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f5e23f35915ae914`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_topt_ctrl_fam.py`](src/verify_topt_ctrl_fam.py), [`lean/ToptCtrlFam.lean`](lean/ToptCtrlFam.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maxim S. Shamsutdinov, Ekaterina S. Lebedeva, Andrei A. Stepanenko et al. ([arXiv:2611.41638](https://arxiv.org/abs/2611.41638), *Continuous family of time-optimal control protocols for various constraints*) study Continuous family of time-optimal control protocols for various constraints.

## Our Verified Contribution

1. **Universal Time-Optimal Duration Reduction proving achieving target state transfer in `1 <= tOpt` below baseline adiabatic duration `tBase` (`tOpt < tBase`) saves `tBase - tOpt` time with `1 ≤ tBase - tOpt`, `tBase - tOpt < tBase`, and `(tBase - tOpt) + tOpt = tBase`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Optimal Quantum-Control Protocol Speedup-Margin Identity) (Python `0/0/0`, `f5e23f35915ae914`):** exact-Q/integer verification.
