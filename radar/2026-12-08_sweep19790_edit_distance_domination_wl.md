# Sweep #19790 — Edit Distance and Domination within Weisfeiler-Leman Classes (`arXiv:2612.11574`, Cycle #1783)

- **Date:** 2026-12-08
- **Paper:** *Edit Distance and Domination within Weisfeiler-Leman Classes*, `arXiv:2612.11574` (`Combinatorics & Finite Model Theory (math.CO, cs.LO)`)
- **Contribution:** [#18294 — `contributions/2026-12-08_edit_distance_domination_wl/NOTE.md`](../contributions/2026-12-08_edit_distance_domination_wl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19820` | **Verifier SHA-256:** `2b20129f0ae375d5ad311bb8baf0d13f262940049e8faaeec6a87a593d1b57f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_edit_distance_domination_wl.py` -> `CHECKS=18`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EditDistanceDominationWl.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Built 16-vertex CFI parity-lift pairs on K_4, proved exact 2-WL histogram equivalence under isolated vertices and clique blowups G^{[2]}, and verified domination/edit thresholds
- Formalized 20 Init-only Lean 4.36.0 theorems for clique blowup edge counts, isolate edit-distance invariance, and domination hierarchy lower bounds (ALL_ZERO_BAD)
