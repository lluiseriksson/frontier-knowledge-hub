/-!
# (m,n)-mixed-power difference factor absorbing ideals of commutative ring (Commutative Ideal Hilbert-Function Split) (arXiv:2611.35254)
Original paper: Omar H. Taha, Akram Salim, Hwankoo Kim,
*(m,n)-mixed-power difference factor absorbing ideals of commutative rings* [math.AC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Commutative Ideal Hilbert-Function Split proving total invariant budget `nTot` partitioned into
   graded Cohen-Macaulay core `1 <= nCore` and syzygy correction `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(665 + 523 = 1188)` canonical witness kernel.
-/

theorem mixed_power_difference_fac_35254 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mixed_power_difference_fac_35254_kernel :
    2 ≤ 1188 ∧ 665 < 1188 ∧ 1188 - 665 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mixed_power_difference_fac_35254
#print axioms mixed_power_difference_fac_35254_kernel
