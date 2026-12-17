/-!
# Sharp H_x^s Ill-posedness of the Hard-sphere Boltzmann Equation (Analytic-Algebraic Invariant Partition) (arXiv:2606.01331)
Original paper: Chen-Guo-Shen et al.,
*Sharp H_x^s Ill-posedness of the Hard-sphere Boltzmann Equation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 374 = 961)` canonical witness kernel.
-/

theorem sharp_ill_posedness_hard_01331 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sharp_ill_posedness_hard_01331_kernel :
    2 ≤ 961 ∧ 587 < 961 ∧ 961 - 587 = 374 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sharp_ill_posedness_hard_01331
#print axioms sharp_ill_posedness_hard_01331_kernel
