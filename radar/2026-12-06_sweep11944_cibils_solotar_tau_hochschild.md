# Sweep #11944 — Happel's Question, Han's Conjecture, and tau-Hochschild (Co)Homology (`arXiv:2509.05135`, Cycle #1057)

- **Date:** 2026-12-06
- **Paper:** *Happel's question, Han's conjecture and tau-Hochschild (co)homology*, `arXiv:2509.05135` (`Representation Theory of Algebras, Homological Algebra & Hochschild Cohomology`)
- **Contribution:** [#11213 — `contributions/2026-12-06_cibils_solotar_tau_hochschild/NOTE.md`](../contributions/2026-12-06_cibils_solotar_tau_hochschild/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11974` | **Lemma ID:** `LEM-2026-12-06-333316416`
- **Verification:** **CLEAN PASS** — 83 zero-float exact-Q/Z checks pass (SHA-256 `f67043afd35cc52b02b2a2ba145b02a18135f25db82784eb6d5c051bde1672de`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exact Alternating Tau-HH Formula (Thm. dim tau HH): relates dim HH^n_tau(Lambda, X) to alternating sums of dim HH^{<n} and sum_{x,y} dim(yXx) dim Tor_i(k_y, _x k).
- Resolution of BGMS Counterexamples: proves tau-Hochschild cohomology remains infinite on Buchweitz-Green-Madsen-Solberg local algebras where ordinary HH^{>= 3} vanishes.
