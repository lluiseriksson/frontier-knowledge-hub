# Sweep #10929 — Sharp A_3-Formality Dichotomy for Pro-p Demushkin Groups at Odd Primes (Fails q=p=3, Holds q=0 or q>=5) (`arXiv:2601.07551`, Cycle #932)

- **Date:** 2026-12-06
- **Paper:** *A_3-formality for Demushkin groups at odd primes*, `arXiv:2601.07551` (`Pro-p Groups, A_infty-Algebras & Galois Cohomology`)
- **Contribution:** [#10380 — `contributions/2026-12-06_pal_quick_demushkin_a3_formality/NOTE.md`](../contributions/2026-12-06_pal_quick_demushkin_a3_formality/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-10959` | **Lemma ID:** `LEM-2026-12-06-333316291`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_pal_quick_demushkin_a3_formality.py`, `-W error`, 40 exact symplectic Darboux F_p cup-product and q=p^f A_3-formality dichotomy checks, sha256 `c7406b75089a0d508aac56cbedf6fe0854a5cb97bb3924b379687a0836a8d40f`) + Lean 4.36.0 (`PalQuickDemushkinA3Formality.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `c7406b75089a0d508aac56cbedf6fe0854a5cb97bb3924b379687a0836a8d40f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Canonical BKS Obstruction Formula (Theorem thm:Demushkin_groups_A3_formality_intro): computes the exact Hochschild obstruction governing A_3-formality of C*(G, F_p).
- Dichotomy q=3 vs q>=5 (Theorems thm:Demushkin_groups_are_formal, thm:Demushkin_p_equal_3): proves A_3-formality holds for all odd-prime Demushkin groups except q=p=3.
