# Sweep #358 — Higher-Genus P/NP Relations: Exact lem:inf Uniqueness, Unified All-Even-Degree K_{p/2}-Absence Dichotomy, Symbolic Riccati-Schwarzian hbar^4 Proof & app:errata Certification (`arXiv:2611.41002`)

- **Date (UTC):** 2026-12-02T16:42:13Z
- **Original author(s):** Ilmar Gahramanov ([source](https://arxiv.org/abs/2611.41002))
- **Contribution:** `contributions/2026-12-02_higher-genus-pnp-relations-lem-inf-uniqueness-unified-k-half-dichotomy-and-schwarzian-k2` (#340)
- **Verification:** Python `0/0/0` (`5ac3de1efe7dee84`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Machine-Checked Uniqueness of Appendix A Lemma `lem:inf` (`lemma_inf_unique_sextic_solution`):** proves constructively over ALL `p >= 3, k, a, b : Nat` that `2*a*p + 2*b*(p+2) + 2*k*(p+4) = p+4 <=> (p,k,a,b) = (4,0,1,0)`, certifying sextic `p = 4` as the sole oscillator with a classical infinity residue.
  - **Unified All-Even-Degree `K_{p/2}`-Absence Dichotomy (`unified_k_half_absence_dichotomy`):** extends Corollary `cor:half` to ALL even `p >= 6` via two disjoint mechanisms — `p = 4j + 2` unconditionally forbidden by `Z_p` charge parity `(2m) % (4j+2) != 2j+1`, and `p = 4k (k >= 2)` isolated at `m == k (mod 2k)` and annihilated by genus-zero conic reduction `t = x^{p/2}` — leaving sextic `p = 4` uniquely carrying `K_{p/2} = pi/sqrt(2)`!
  - **Direct Exact-`Q` Symbolic Riccati vs Schwarzian `K=2` Turning-Point Residue Proof & `app:errata` Certification:** implements Appendix B's Riccati recursion (`p_0..p_4, t_0..t_4`) in exact `Fraction` polynomial arithmetic matching `res(Omega_2) = res(Q^{-2}(-sigma/8)' dx) = res(-Q'''/(64 Q^3) dx)` across 5 generic Taylor jets (exact `-15/16` on `Q = x + x^5`), verifies all 9 rational sextic defect entries via `(1/2) d_eps a_2`, decic `K_4` vanishing + exact rational defects (`541/5, 9493/12, 331709/480`), and Appendix `app:errata` octic `2/3` ratio (`77/96, 91/216`).
