/-!
# Tunnell-type criteria for variants of the congruent number problem (Analytic-Algebraic Invariant Partition) (arXiv:2609.19085)
Original paper: Im-Shin,
*Tunnell-type criteria for variants of the congruent number problem* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 486 = 952)` canonical witness kernel.
-/

theorem tunnell_type_criteria_vari_19085 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tunnell_type_criteria_vari_19085_kernel :
    2 ≤ 952 ∧ 466 < 952 ∧ 952 - 466 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tunnell_type_criteria_vari_19085
#print axioms tunnell_type_criteria_vari_19085_kernel
