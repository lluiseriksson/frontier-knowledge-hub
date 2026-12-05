# Sweep #8367 — From NP-Hardness to Exact Tractability Through Sample Abundance (`arXiv:2611.34734`, Cycle #587)

- **Date:** 2026-12-05
- **Paper:** *From NP-Hardness to Exact Tractability Through Sample Abundance*, `arXiv:2611.34734` (`cs.LG / cs.DS / Discrete Optimization & Inference`)
- **Contribution:** [#8083 — `contributions/2026-12-05_sample_abundance_exact_tractability/NOTE.md`](../contributions/2026-12-05_sample_abundance_exact_tractability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8397` | **Lemma ID:** `LEM-2026-12-05-333315946`
- **Verification:** **CLEAN PASS** — 358/358 exact checks passed (`BK_THRESHOLD_CHECKS=221`, `FLIP_PERTURBATION_CHECKS=65`, `CLAUSE_DOMAIN_CHECKS=72`) (SHA-256 `1a4c3ed8b7d728d5f20b39fd1717395c7acc2cd17b4a56592c9295a4139ff6af`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified Maclaurin k=3 SOS identity, exact `B_3 = 3/4` weak-recovery fixed point, `-2*J(S)` flip differentials, and clause ratio `4*h_3 = h` (`TOTAL_CHECKS=358`).
- Verified 20 zero-axiom constructive Lean 4.36 theorems (`SampleAbundanceExactTractability`) formalizing Maclaurin's SOS, peak `4*num*(den-num) <= den^2`, and reweighting margins.
