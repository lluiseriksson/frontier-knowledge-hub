# Sweep #343 — Thermodynamic Limits of Module-Lattice Quantum Algorithms: Exact Copy-Count Closed Forms & >110x/>150x Held-Energy Concavity Sharpening (`arXiv:2612.02416`)

- **Date (UTC):** 2026-12-02T15:22:42Z
- **Original author(s):** Ralf Riedinger ([arXiv:2612.02416](https://arxiv.org/abs/2612.02416))
- **Contribution:** `contributions/2026-12-02_lattice-thermodynamic-limits-exact-copy-closed-forms-and-100x-held-energy` (#325)
- **Verification:** Python `0/0/0` (`c54bf49c613cc502`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `0 Quot.sound`, `3` `[propext]`-only + `2` axiom-free)
- **Key verified results:**
  - **Exact Integer Closed Forms for Part-5 & Part-1 Copy Counts (Table 2 / Appendix A):** proves universally by induction in Lean 4 that `r^2*(N_c/mu_bar) + (K+1)*r^2 + 2 = (2*r^2+2)*w^K` (`w=r^2+1`, strictly exceeding paper's `2*w^K` for all `r>=1, K>=2`) and `r*(N_{c,Part1}/mu) + 1 = (r+1)*w^K`.
  - **Universal Concavity Sharpening of Kept-Register Held Energy (Appendix C & Table 1):** exact ZERO-AXIOM integer inequalities `2^32 < 3^21` (`h(1/4) < 6/7 <= (kappa-1)/kappa` for all `kappa >= 7`) and `2^49 < 3^9 * 5^15` (`h(3/8) < 23/24` for all `m >= 86, kappa >= 24`) prove `E_held > (3*log2(N_q)/8)*S*k_B*T*ln2` — **`>112x` at 2.7 K, `>150x` at $T_{\mathrm{dS}}$, `>235x` at `m=1024`**, strictly lowering Table 1 kept-register rank thresholds from **`86 -> 84`** (2.7 K) and **`208 -> 189`** ($T_{\mathrm{dS}}$, `-19` ranks)!
  - **Pure-Integer Audit of Tables 1 & 2:** independently certifies all 4 Table 1 rank transitions `(249, 86, 208, 212)` and `m=1024` bit-lengths `(840.1, 601.1, 626.0, 627.0)` without a single floating-point operation.
