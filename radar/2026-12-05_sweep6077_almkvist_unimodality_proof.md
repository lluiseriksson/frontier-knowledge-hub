# Sweep #6077 — Proof of Almkvist's Conjecture on Unimodality of Partition Polynomials (`arXiv:2609.23779`, Cycle #447)

- **Date:** 2026-12-05
- **Paper:** *Proof of Almkvist's conjecture on the unimodality of partition polynomials*, `arXiv:2609.23779` (`math.CO`)
- **Contribution:** [#5901 — `contributions/2026-12-05_almkvist_unimodality_proof/NOTE.md`](../contributions/2026-12-05_almkvist_unimodality_proof/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-6102` | **Lemma ID:** `LEM-2026-12-05-333315807`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `a940f53490a6823676976dd8366fc0cc98008753eef676205d8d0e44f6b03dac`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Abdallah-McDaniel n=2 parity dichotomy and mapped the exact r=3 odd failures at n in {2,4,6,8,9,10} (failing at j=3,9,19,35,45,55) confirming sharpness of Almkvist's n >= 11 threshold, plus Proposition sc:small factorization for k=1..5.
Certified Lemma fd:initial truncated nonnegativity (r=21..24), exact identity B_{r,n}(j) = sum u_{n,l}*c_n(j-rl) (n=5,6), and CRT period factorizations M_n = lcm(2..n) through M_{11} = 27720.
Reconstructed all M_5 = 60 exact cubic polynomials P_s(x) over Q with uniform leading coeff 1/720, confirmed all 13 negative-extension zeros on [-13, -1] and Appendix B periods p_{5,1}=2, p_{5,2}=1, plus 20 zero-axiom Lean 4.36.0 theorems.
