# Cycle #2190 — Propagator Backflow Hubbard Remainder Decomposition (`arXiv:2612.11302`)

- **Paper:** Zhaochen Liu, Lu Zhang, *Propagator Backflow: Fermionic Wave Functions from Configuration-Conditioned Imaginary-Time Evolution*, [`arXiv:2612.11302`](https://arxiv.org/abs/2612.11302) (`cond-mat.str-el`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_propagator_backflow_hubbard_remainder.py`](./verify_propagator_backflow_hubbard_remainder.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PropagatorBackflowHubbardRemainder.lean`](./lean/PropagatorBackflowHubbardRemainder.lean)

## Verified Core Results
1. **Configuration-Conditioned Hartree Partition (`eq:hx`, `eq:remainder`):** Exact operator-algebra checks confirming $n^y_{\uparrow} n^y_{\downarrow} - (n^x_{\downarrow} n^y_{\uparrow} + n^x_{\uparrow} n^y_{\downarrow} - n^x_{\uparrow} n^x_{\downarrow}) = (n^y_{\uparrow} - n^x_{\uparrow})(n^y_{\downarrow} - n^x_{\downarrow})$ across all binary spin Fock configurations $\{0, 1\}^2$.
2. **Bounded Site Residual Weights (`eq:remaindervalue`):** Exact verification that $\omega_i(x, y) \in \{-1, 0, 1\}$, $\omega_i(x, x) = 0$, and global diagonal remainder cancellation $R_x(x) = 0$.
