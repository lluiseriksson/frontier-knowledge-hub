# Sweep #18787 — Resolution of the Manickam-Miklos-Singhi Conjecture for Nonnegative k-Sums (n >= 4k) (`arXiv:2612.08455`, Cycle #1670)

- **Date:** 2026-12-08
- **Paper:** *Proof of the MMS conjecture*, `arXiv:2612.08455` (`Extremal Set Theory, Johnson Schemes & Fractional Matchings (math.CO)`)
- **Contribution:** [#17520 — `contributions/2026-12-08_mms_conjecture_proof/NOTE.md`](../contributions/2026-12-08_mms_conjecture_proof/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18817` | **Lemma ID:** `LEM-2026-12-08-333317029`
- **Verification:** **CLEAN PASS** — python -W error verify_mms_conjecture_proof.py -> CHECKS=38/38, OVERALL: ALL PASS; lean -DwarningAsError=true MmsConjectureProof.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `bb2d4782b997a40e15e0a9036183e5d3128b47769316b88e4b85c3612604aee0`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q spectral verification of Proposition prop:variance and Corollary positive (eq:ppart) positive-part inequality on Johnson J(N,r) and Kneser K(N,r) graphs
Exact verification of star minimum C(n-1,k-1) for n >= 4k alongside n=3k+1 counterexample (35 < 36) and n=2k+1 sharpness ratio (k+1)/(2k)
Exact rational checks of Lemma negative and Lemma test endpoint comparisons plus 20 constructive Init-only Lean 4.36.0 theorems
