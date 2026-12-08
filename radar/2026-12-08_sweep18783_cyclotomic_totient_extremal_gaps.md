# Sweep #18783 — Resolution of Ambrosino-Hong-Lee Totient Bound & Zhang Cyclotomic Gap Multiplicity (`arXiv:2611.22795`, Cycle #1666)

- **Date:** 2026-12-08
- **Paper:** *The totient bound and extremal gaps in cyclotomic polynomials*, `arXiv:2611.22795` (`Number Theory, Cyclotomic Polynomials & Extremal Coefficient Gaps (math.NT)`)
- **Contribution:** [#17516 — `contributions/2026-12-08_cyclotomic_totient_extremal_gaps/NOTE.md`](../contributions/2026-12-08_cyclotomic_totient_extremal_gaps/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18813` | **Lemma ID:** `LEM-2026-12-08-333317025`
- **Verification:** **CLEAN PASS** — python -W error verify_cyclotomic_totient_extremal_gaps.py -> CHECKS=546/546, OVERALL: ALL PASS; lean -DwarningAsError=true CyclotomicTotientExtremalGaps.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `868c09256654572d56577232a03d0914d046457a8275c170f20ece7377ffc1d9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Z[x] construction of Phi_{mp}(x) confirming Theorem thm:main across squarefree odd m in {3,5,7,15,21}: p < m => g < phi(m), p > m => g = phi(m) occurring 2*floor(p/m) times
Exact verification of endpoint pairs (jm-d, jm) with coeffs (-1,+1) and (D-jm, D-jm+d) with (+1,-1), Corollary cor:odd-radical for m=9,25, and Proposition prop:trunc
Exact verification of Propositions prop:block & prop:even-block on cyclic runs of d-1 zeros in G_i mod x^m-1 alongside 20 constructive Lean 4.36.0 theorems
