# Sweep #19898 — A proof of Kendall's Markov group conjecture (`arXiv:2612.11188`, Cycle #1891)

- **Date:** 2026-12-08
- **Paper:** *A proof of Kendall's Markov group conjecture*, `arXiv:2612.11188` (`Markov Semigroups & Probability Theory (math.PR)`)
- **Contribution:** [#18402 — `contributions/2026-12-08_kendall_markov_group_conjecture/NOTE.md`](../contributions/2026-12-08_kendall_markov_group_conjecture/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19928` | **Verifier SHA-256:** `fd11101437782f1932882232396bb4413a9c0316326ff69f1f20cec44dfba163`
- **Verification:** **CLEAN PASS** — `python -W error verify_kendall_markov_group_conjecture.py` -> `CHECKS=69`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true KendallMarkovGroupConjecture.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Taylor-series exp(tQ) inverses and l^1 operator norm identity ||Q||_1 = 2 sup q_j, confirming t||A|| <= (1/2)||T(t)^{-1}||^2 and exit rate caps
- Formalized 20 Init-only Lean 4.36.0 theorems for the exact factor-2 equivalence between ||A|| and sup q_j bounds, overlap weights 2 D^2 eps, and TV bounds (ALL_ZERO_BAD)
