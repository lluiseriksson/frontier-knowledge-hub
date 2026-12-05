# Cycle #567 — Independent AArch64 Multi-Checker Reproduction of Lean RH/GRH (`arXiv:2611.39024`)

- **Paper:** *From Proof Construction to Independent Checking: Reproducing the Lean Verification of RH and Dirichlet GRH on AArch64*
- **Author:** Zoltán Gábor Molnár (Budapest University of Technology and Economics)
- **arXiv ID:** `2611.39024` (`cs.LO`, local source `papers/2611_39024/Proof_checking_on_AArch64.tex`, 151 lines)
- **Domain:** Formal Verification / Proof Checking / Automated Reasoning (Lean 4, AArch64 Comparator)

## 1. Audited Metrics & Multi-Checker Verification Architecture (`Tabs. 1–4`)

1. **Construction vs. Checking Compression (`Sec. 1`):**
   - Compares Alpöge's initial release (`17,374,215` physical lines) against Sernau's compact `lsernau/grh-lean` (`72fead10`, Lean `4.35.0`, Mathlib `56a00585`): `112,827` physical lines and `76,149` nonblank/noncomment code lines across `794` modules (exact physical reduction `153.99x`, noncomment code density `76,149 / 112,827 = 67.49%`), alongside a cached `802`-module community check (`7c4ccbd6`, Lean `4.37.0-rc1`) completing in `28.319 s`.
2. **Challenge vs. Solution Comparator Protocol (`Sec. 2`, `Tab. 2`):**
   - Verifies exact declaration matching and strict axiom whitelisting (`{propext, Quot.sound, Classical.choice}`, rejecting `sorryAx`) across the `5` named targets:
     `riemannHypothesis`, `riemannZeta_eq_zero_re`, `LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`, and `LFunction_eq_zero_re_of_isPrimitive`.
3. **Eight-Core AArch64 Workload & Seven-Checker Audit (`Sec. 3`, `Tabs. 3–4`):**
   - NVIDIA DGX Spark (AArch64, pinned CPUs `0–7`): standalone build (`9,843` Lake jobs in `2,924 s` = `48 min 44 s`, `48 GiB` cap); Bubblewrap paranoid Comparator (`9,056` challenge + `9,841` solution jobs, including `8,625` Mathlib builds + `1,216` non-Mathlib dependency/proof jobs, in `13,635 s` = `3 h 47 min 15 s`, `72 GiB` cap).
   - Seven sequential kernel/checker acceptances: `nanoda`, Lean paranoid, `lean4lean` (`204,580` decls), `nanoda`, `con-leche` (`204,583` decls), `con-ron` (`204,583` decls), and Lean default (`+3` declaration count gap between `lean4lean` and `con-leche`/`con-ron`), backed by `34` SHA-256 validated archive files (`doi:10.5281/zenodo.24615971`).

## 2. Verification Artifacts

- `verify_lean_rh_aarch64_checking.py`: Pure-stdlib exact integer/rational verification of line compression ratios (`17,374,215` vs `112,827` / `76,149`), Lake job decompositions (`9,841 = 8,625 + 1,216`), duration/speedup exact rationals (`13,635 / 2,924`), challenge-solution DAG & axiom-whitelist policy soundness (`sorryAx` rejection vs whitelist subset closure), 7-checker declaration delta (`204,583 - 204,580 = 3`), and anchor interval monotonicity.
- `LeanRhAarch64Checking.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
