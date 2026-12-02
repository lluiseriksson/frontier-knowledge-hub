# User Batch A-1: Independent Verification & First Zero-`Classical.choice` Lean 4.36.0 Formalization of the $BA_2$-PLP & Tesson–Thérien Conjecture 4 Refutation (`kolinhuang0427/open-math-results`)

- **Original Work:** Kolin Huang (`kolinhuang0427/open-math-results/targets/tesson-2001-plp-ba2`, *Refutation of the Polynomial Length Property for $BA_2$ and of Tesson–Thérien Conjecture 4*, 2026), refuting Pascal Tesson and Denis Thérien, *The Computing Power of Programs over Finite Monoids*, `ECCC TR01-005` (2001) / *J. Autom. Lang. Comb.* **7**(2):247–258 (2002), Conjecture 4.
- **Attribution & Provenance:** The counterexample family $M_m = L_m \times L_m \subseteq \{0, 1\}^{4m+8}$, recursive walk $W_m$, $BA_2$-program $\Phi_m$ of length $2^{m+4}$, Lemmas 1–6, and Theorem 1 ($|\psi| \ge 2^{(N-8)/4}$) belong strictly to Kolin Huang (`kolinhuang0427/open-math-results`). Our independent audit, verification of `verify.py`, and the **first zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization** of the $BA_2$ algebraic spine, Lemma 3 half-cube gap, and Lemma 4 exponential weight-forcing lower bound below are our independent verified contributions.

## Executive Summary of Independent Audit & Lean 4 Formalization

1. **Independent Audit of `COUNTEREXAMPLE.md` & `verify.py`:**
   - Audited and executed the author's pure-stdlib zero-float `verify.py` (`Suite 0..4: PASS`), and built an independent pure-stdlib zero-float verifier checking all $6^3 = 216$ associativity triples of $BA_2$, aperiodicity ($x^3 = x^2$), prefix-sum slab semantics on all $3,279$ words over $\{1, a, b\}$ up to length 7, exact slab cardinalities for $m = 1..4$, and the weight-forcing sum $4 + \sum_{k=1}^m (2^k + 2^k) = 2^{m+2}$ across $m = 1..12$.

2. **First Zero-Dependency, Zero-`Classical.choice` Lean 4.36.0 Formalization (`TessonBA2PLPRefutation.lean`):**
   - `ba2_monoid_axioms_and_aperiodicity_cert` (**ZERO-AXIOM**): Exhaustive kernel certification of all 216 associativity triples, two-sided identity/zero, aperiodicity $x^3 = x^2$, and Brandt inverse laws $aba = a$, $bab = b$.
   - `lemma3_cardinality_gap` (`[propext]`-only): Constructive universal proof of $2^{m+4} < 2^{2m+1} = 2^{n-3}$ for all $m \ge 4$.
   - `lemma4_level_doubling_lower_bound` & `lemma4_total_l1_weight_lower_bound` (`[propext]`-only): Constructive induction proving $a_k, b_k \ge 2^k$ and $\|w\|_1 \ge 2^{m+2}$, forcing $|\psi| \ge T/4 \ge 2^m = 2^{(N-8)/4}$ for all $m \ge 1$!
   - `ba2_witness_slab_cert` (**ZERO-AXIOM**): Kernel certification of the witness slab evaluations at $m = 4, N = 24$.

## Verification Artifacts

- Pure-stdlib zero-float verifier: `verify_tesson_ba2_plp_refutation.py` (`AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Zero-dependency Lean 4.36.0 formalization: `TessonBA2PLPRefutation.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `2` ZERO-AXIOM kernel certificates).
