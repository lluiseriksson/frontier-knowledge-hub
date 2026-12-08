# Edit Distance and Domination within Weisfeiler-Leman Classes (`arXiv:2612.11574`)

- **Cycle:** `#1783` | **Contrib:** `#18294` | **Sweep:** `#19790`
- **Opportunity ID:** `OPP-2026-12-08-19820`
- **Domain:** `Combinatorics & Finite Model Theory (math.CO, cs.LO)`
- **Python Verifier (`-W error`):** [`verify_edit_distance_domination_wl.py`](./verify_edit_distance_domination_wl.py) — `CHECKS=18`, `OVERALL: ALL PASS`, `CERT_SHA256=2b20129f0ae375d5ad311bb8baf0d13f262940049e8faaeec6a87a593d1b57f6`
- **Lean 4.36.0 Module:** [`lean/EditDistanceDominationWl.lean`](./lean/EditDistanceDominationWl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves k-WL equivalence allows Omega((1/4 - eps) n^2) edit distance at logarithmic WL dimension and Theta_k(ln n) domination gaps (k+1 vs (1/k) log_2 n).

- Built 16-vertex CFI parity-lift pairs on K_4, proved exact 2-WL histogram equivalence under isolated vertices and clique blowups G^{[2]}, and verified domination/edit thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems for clique blowup edge counts, isolate edit-distance invariance, and domination hierarchy lower bounds (ALL_ZERO_BAD)
