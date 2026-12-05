# Relative Brauer Groups and Kummer Sequence without Characteristic Constraint in the `fppf` Topology (arXiv:2609.04760)

- **Author:** Sourayan Banerjee (IIT Kharagpur)
- **Core Results:**
  - **Sheaf-Torsor Map (`Theorem thetafp`):** For any faithful affine morphism of noetherian schemes `f: X -> S`, constructs `theta_fppf: Br(f) -> H^1_fppf(S, (f_* O_X^x / O_S^x)_fppf)` via sheaf torsors, overcoming the failure of Cech-vs-fppf cohomology coincidence.
  - **Characteristic-Free Relative Kummer Sequence (`Theorem 2 & 3`):** For any faithfully flat finite morphism `f: X -> S` of noetherian schemes and ANY integer `n >= 1` (including `n = p^k` in characteristic `p > 0`), proves exactness of `0 -> mu_n^f -> (f_* O_X^x / O_S^x)_fppf --[n]--> (f_* O_X^x / O_S^x)_fppf -> 0`, yielding `0 -> Pic(f) otimes Z/nZ -> H^1_fppf(S, mu_n^f) -> _n H^1_fppf(S, I_fppf) -> 0`.
  - **Subintegral Cohomology Vanishing vs Non-Vanishing (`Theorem 4`):** For finite subintegral `f: A -> B` with `char(A) = m > 0`, `H^i_fppf(Spec A, mu_n^f) = 0` for all `i >= 0` when `n` is invertible in `A`, whereas for `m = p` and `n = p^k`, `H^i_fppf` need not vanish in general.
- **Verification:** `verify_fppf_relative_brauer_kummer.py` + `FppfRelBrauerKummer.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).