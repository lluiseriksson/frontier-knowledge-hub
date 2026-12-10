# Sweep #28309 — An explicit relative lower bound for the height (`arXiv:2612.08848`, Cycle #3183)

- **Date:** 2026-12-10
- **Paper:** *An explicit relative lower bound for the height*, `arXiv:2612.08848` (`Number Theory (math.NT)`)
- **Contribution:** [#25438 — `contributions/2026-12-10_explicit_relative_height/NOTE.md`](../contributions/2026-12-10_explicit_relative_height/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28214` | **Verifier SHA-256:** `b650a58430e5acccc9418a8c24b242cdd3c1f751cd4197a4eabbf7d12bcce506`
- **Verification:** **CLEAN PASS** — `python -W error verify_explicit_relative_height.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ExplicitRelativeHeight.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Diophantine height suites confirming 1/(2C^4) >= c^{-1}*(lld/ld) threshold, Lehmer palindrome symmetry P(1)=-1, P(-1)=1, and |H_p| >= min(e_p, p)
- Formalized 20 Init-only Lean 4.36.0 theorems including relative_height_c_condition, lehmer_poly_eval_one, and galois_degree_divides (ALL_ZERO_BAD)
