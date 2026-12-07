# Sweep #15288 — Condensed Mathematics and Grothendieck-HRR on P^n (`arXiv:2605.11731`, Cycle #1286)

- **Date:** 2026-12-07
- **Paper:** *Condensed Mathematics and Complex Geometry*, `arXiv:2605.11731` (`math.AG`)
- **Contribution:** [#14290 — `contributions/2026-12-07_clausen_scholze_condensed_hrr/NOTE.md`](../contributions/2026-12-07_clausen_scholze_condensed_hrr/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-15318` | **Lemma ID:** `LEM-2026-12-07-333316645`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float + Lean 4.36.0 (`239/239` exact-Q checks, SHA-256 `28a67681...`, `20/20` Lean theorems, `BAD_AXIOMS=0`) (SHA-256 `28a67681`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact Bernoulli Todd power series and HRR equality int_{P^n} ch(O(m)) td(T_{P^n}) = binom(m+n,n) for n=1..6 and m=-7..8.
Checked Serre duality parity, Kodaira vanishing bands -n <= m <= -1, Koszul alternating sums in K_0, and l^1 vs l^2 norm gap for Radon non-completeness.
Formalized 20 zero-axiom Lean 4.36.0 theorems covering symbolic P^1 HRR, P^2/P^3 HRR grids, Serre duality, Koszul K_0 relations, and Chern multiplicativity.
