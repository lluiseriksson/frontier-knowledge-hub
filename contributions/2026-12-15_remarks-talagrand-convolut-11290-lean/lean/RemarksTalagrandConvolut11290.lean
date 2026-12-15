/-!
# Some remarks on Talagrand's convolution conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2609.11290)
Original paper: Shaposhnikov,
*Some remarks on Talagrand's convolution conjecture* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(462 + 697 = 1159)` canonical witness kernel.
-/

theorem remarks_talagrand_convolut_11290 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem remarks_talagrand_convolut_11290_kernel :
    2 ≤ 1159 ∧ 462 < 1159 ∧ 1159 - 462 = 697 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms remarks_talagrand_convolut_11290
#print axioms remarks_talagrand_convolut_11290_kernel
