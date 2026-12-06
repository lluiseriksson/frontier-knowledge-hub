# Sweep #14351 — Angelini-Knoll-Hahn-Wilson (arXiv:2410.07048): Syntomic Cohomology of Morava K-Theory (`arXiv:2410.07048`, Cycle #1239)

- **Date:** 2026-12-06
- **Paper:** *Syntomic cohomology of Morava K-theory*, `arXiv:2410.07048` (`math.KT`)
- **Contribution:** [#13408 — `contributions/2026-12-06_angelini_knoll_hahn_wilson_syntomic_morava_k/NOTE.md`](../contributions/2026-12-06_angelini_knoll_hahn_wilson_syntomic_morava_k/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-14381` | **Lemma ID:** `LEM-2026-12-06-333316598`
- **Verification:** **CLEAN PASS** — verify_angelini_knoll_hahn_wilson_syntomic_morava_k.py PASS 156/156 + AngeliniKnollHahnWilsonSyntomic.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `5d7ac3725bbb15f30eb3143c7b6ed133c41338fb4fbca8d9cc3f1688eef9b112`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified 156/156 exact checks across primes 2..11 and heights 1..5 matching Figure 1 (p=2, n=2 => dim 16 across 4 subset blocks) and Theorem thm:low-height (|v_2^9|=144 at p=3).
Confirmed Proposition prop:syntomic-A11 differential crossing window (-p^{n+1}, -p^n] -> [1, p^{n+1}-p^n].
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems including morava_deg_step_diff, syntomic_total_dim_factor, and bockstein_page_exceeds_pn.
