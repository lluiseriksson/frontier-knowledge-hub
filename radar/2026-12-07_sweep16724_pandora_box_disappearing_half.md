# Sweep #16724 — Pandora's Box with Disappearing Boxes: Unconditional Half (`arXiv:2612.07197`, Cycle #1387)

- **Date:** 2026-12-07
- **Paper:** *Pandora's Box with Disappearing Boxes: An Unconditional Half and Its Limits*, `arXiv:2612.07197` (`cs.DS/cs.GT`)
- **Contribution:** [#15647 — `contributions/2026-12-07_pandora_box_disappearing_half/NOTE.md`](../contributions/2026-12-07_pandora_box_disappearing_half/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-16754` | **Lemma ID:** `LEM-2026-12-07-333316746`
- **Verification:** **CLEAN PASS** — 201/201 exact Markov DP lem:cov, rem:step2, lem:countingid & thm:main half-OPT checks pass (SHA-256 `694201e13d603a7483a8e64bfbb33967768e493ff52ad564ef68e5e8c8b5fb86`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified via exact rational Markov DP that E[Pi_k | C_k = c] is nonincreasing in c and E[x^{C_k} Pi_k] >= E[x^{C_k}] E[Pi_k] (lem:cov, eq:cov) across x in {1/2, 2/3, 3/4, 4/5}.
- Verified Remark rem:step2 product bound on E[Pi_{k+1}] and Lemma lem:countingid exact expectation E[x^{-C}] = 1 + n(1-x)/x for n=1..7.
- Verified Theorem thm:main threshold rule E[u(ALG(t*))] >= t* >= OPT/2 on exact tight rational instances, plus 20 zero-axiom constructive Lean 4.36.0 theorems.
