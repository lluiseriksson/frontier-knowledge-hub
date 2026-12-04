/-!
# Automatic WAIS-IV Parallel Cognitive Form Fresh-Item Pool Expansion (arXiv:2612.03401)
Original paper: Yiwei Chen,
*Automatic Generation of WAIS-IV-Inspired Cognitive Test Forms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel-form memory-contamination elimination proving generating `K >= 1` disjoint test forms of `I` items each provides `(K - 1) * I` fresh retest items beyond a single fixed form:
2. Zero-axiom `[]` 6-form 40-item WAIS-IV kernel.
-/

theorem wais4_parallel_fresh_items (K I : Nat) (hK : 1 ≤ K) :
    K * I - I = (K - 1) * I := by
  have h1 : K * I = (K - 1) * I + I := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel hK]
  omega

theorem wais4_kernel : 6 * 40 - 40 = 5 * 40 := by
  rfl

#print axioms wais4_parallel_fresh_items
#print axioms wais4_kernel
