# Sweep #6063 — Even Quantum Advice is Unlikely to Solve PP (`arXiv:2403.09994`, Cycle #433)

- **Date:** 2026-12-05
- **Paper:** *Even Quantum Advice is Unlikely to Solve PP*, `arXiv:2403.09994` (`cs.CC`)
- **Contribution:** [#5887 — `contributions/2026-12-05_quantum_advice_pp_collapse/NOTE.md`](../contributions/2026-12-05_quantum_advice_pp_collapse/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6088` | **Lemma ID:** `LEM-2026-12-05-333315793`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `3ddd41aa74072e34cce152fcea8d673f60d47e515dfa66682e75fe04e893127f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified the Marriott-Watrous 2-state Markov chain Pr[y_i=1] = ((2p-1)^i + 1)/2 in exact Fraction arithmetic over 12 iterations for p in {3/5, 4/5, 9/10}.
Audited YQP* <= APP bounds across m = 1..20 with q = max(2m, 10) (82863/98470 > 0.84 vs 15607/92070 < 0.20 at m=5,q=10) and confirmed threshold failure at (m=4,q=8).
Verified a 16-eigenstate Watrous 5^{t(n)} GapP ensemble (YES 27621/31690 vs NO 4069/31690) and formalized 20 zero-axiom Lean 4.36.0 theorems.
