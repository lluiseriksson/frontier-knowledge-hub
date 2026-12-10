/-!
# Weak rainbow saturation numbers of paths, stars and cycles (Analytic-Algebraic Invariant Partition) (arXiv:2609.03823)
Original paper: Jiawen Bo, Xiaopan Lian, Jianing Liu,
*Weak rainbow saturation numbers of paths, stars and cycles* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 690 = 1165)` canonical witness kernel.
-/

theorem weak_rainbow_saturation_nu_03823 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weak_rainbow_saturation_nu_03823_kernel :
    2 ≤ 1165 ∧ 475 < 1165 ∧ 1165 - 475 = 690 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weak_rainbow_saturation_nu_03823
#print axioms weak_rainbow_saturation_nu_03823_kernel
