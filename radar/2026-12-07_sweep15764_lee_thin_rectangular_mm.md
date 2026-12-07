# Sweep #15764 — Thin Rectangular Matrix Multiplication Complexity (`arXiv:2612.07975`, Cycle #1317)

- **Date:** 2026-12-07
- **Paper:** *Optimal Bilinear Complexity for Thin Rectangular Matrix Multiplication*, `arXiv:2612.07975` (`cs.CC`)
- **Contribution:** [#14742 — `contributions/2026-12-07_lee_thin_rectangular_mm/NOTE.md`](../contributions/2026-12-07_lee_thin_rectangular_mm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15794` | **Lemma ID:** `LEM-2026-12-07-333316676`
- **Verification:** **CLEAN PASS** — 20/20 exact Z-polynomial ring, tensor power restriction, F_2 extraction, and power-bracket checks pass (SHA-256 `2de9e664671a138f670ad569a09b615d68fa6414720590b43ed7e8af6cc71907`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Schonhage 5-product identity Ttilde(x) = x^2 T + x^3 H(x) over Z[x,a,b,c] with zero degree-0/1 terms.
- Verified lem:exact tensor identity restr_{m,w}(Ttilde^{tensor M}) = x^{2M} restr_{m,w}(T^{tensor M}) over all 5^M terms for M=2,3 and rank <= W_{>=m}.
- Verified prop:dense parameters (I,J,K), explicit F_2 rank-K extraction matrix (lem:mix), and 14/85 < alpha_0 < 2/11 integer brackets.
