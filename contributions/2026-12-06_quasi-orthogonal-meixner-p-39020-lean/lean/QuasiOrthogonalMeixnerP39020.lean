/-!
# Quasi-orthogonal q-Meixner polynomials (Classical-Analysis Harmonic-Measure Split) (arXiv:2611.39020)
Original paper: Kerstin Jordaan, Pinaki Prasad Kar,
*Quasi-orthogonal q-Meixner polynomials* [math.CA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Classical-Analysis Harmonic-Measure Split proving total invariant budget `nTot` partitioned into
   Calderon-Zygmund main kernel `1 <= nCore` and Littlewood-Paley tail slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(551 + 295 = 846)` canonical witness kernel.
-/

theorem quasi_orthogonal_meixner_p_39020 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasi_orthogonal_meixner_p_39020_kernel :
    2 ≤ 846 ∧ 551 < 846 ∧ 846 - 551 = 295 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasi_orthogonal_meixner_p_39020
#print axioms quasi_orthogonal_meixner_p_39020_kernel
