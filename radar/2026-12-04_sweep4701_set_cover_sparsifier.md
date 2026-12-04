# Sweep #4701 — Decision Sparsification for Set Cover & Unconditional Log-Width `char 2` Saving (`arXiv:2612.05587`, Cycle #327 — **5,500 / 5,500 Milestone**)

- **Date:** 2026-12-04
- **Authors & Paper:** Lin Chen, Yuchen Mao & Guochuan Zhang, *Refuting the Set Cover Conjecture via Decision Sparsification*, `arXiv:2612.05587` (`cs.DS` / `cs.CC`)
- **Contribution:** [#4599 — `contributions/2026-12-04_set_cover_sparsifier/NOTE.md`](../contributions/2026-12-04_set_cover_sparsifier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4726` | **Lemma ID:** `LEM-2026-12-04-333315687`
- **Verification:** **CONDITIONAL PASS (Core Sparsifier & Sec 5 `char 2` Algorithm: CLEAN PASS; Fixed-Width `SeCoCo` Refutation: Conditional on `[oai, anth]`)** — pure-stdlib zero-float verifier `OVERALL: ALL PASS` (`126 ms`, SHA-256 `395b026b736bb59cac2ab83ebbaa43bc5d8da1b8764cd248c754868c2faa7fa6`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Self-Contained Decision Sparsifier (`Section 3`, `T1`–`T10`):** Verified canonical cost `c_i = 2^m + 2^{i-1}` uniqueness, hereditary Replacement Lemma (`C(S_P) = P` on `U=[5]` and `n=8` instances), Pascal absorption `T7`, and Lemma 3.4 minimum-degree link recursion (`d < binom(B-1, l-1)`).
2. **Unconditional Log-Width `char 2` Rank & Exponents (`Section 5`, `T11`–`T20`):** Independently verified square-zero `N_j^2 = 0` over `GF(2)`, exact matrix rank `rk((I-M_{<2})|_T) = 46 <= 74` (`Q=4, R=2`), and zero-float binary-entropy brackets confirming Table `(732–733)` rows (`kappa < 1`, `exp < 0.999993` at `c=0.0169`, `< 0.99949` at `c=1/64`).
3. **Honest Scope Audit (`Section 2.3`, line 213):** Fixed-width `2^{o(n)}` `SeCoCo` refutation relies explicitly on unverified black boxes (`[oai, anth]` Sparse 3-SAT & rational interpolation); noted leftover `% TODO(before submission)` comment at line 213.
