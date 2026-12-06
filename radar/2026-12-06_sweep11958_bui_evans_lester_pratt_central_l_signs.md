# Sweep #11958 — Sign Changes of Products of Central L-Values of Twisted Newforms (`arXiv:2611.36069`, Cycle #1071)

- **Date:** 2026-12-06
- **Paper:** *The signs of products of central L-values of twists of modular forms*, `arXiv:2611.36069` (`Analytic Number Theory, Modular Forms & Automorphic L-Functions`)
- **Contribution:** [#11227 — `contributions/2026-12-06_bui_evans_lester_pratt_central_l_signs/NOTE.md`](../contributions/2026-12-06_bui_evans_lester_pratt_central_l_signs/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11988` | **Lemma ID:** `LEM-2026-12-06-333316430`
- **Verification:** **CLEAN PASS** — 30 zero-float exact-Q/Z checks pass (SHA-256 `56dd89fa02b6d5656ce98f07d4911620c868aa3318ded45b26a61000e88eb261`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Unconditional & GRH Positive Proportion (Thms. 1 & 2): balances Proposition 1 (unconjugated lower bound >> q) against Proposition 2 (|M|^2 cancellation o(q)) via Cauchy-Schwarz.
- Quantitative Non-Tiny Gap (Thm. 3): rules out accumulation near zero using multi-scale Euler-product mollifiers M_{1/2,f}(chi).
