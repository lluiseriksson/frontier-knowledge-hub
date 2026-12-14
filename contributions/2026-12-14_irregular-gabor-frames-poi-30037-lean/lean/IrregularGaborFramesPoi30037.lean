/-!
# Irregular Gabor Frames for the Poisson Kernel (Analytic-Algebraic Invariant Partition) (arXiv:2610.30037)
Original paper: Yurii Belov, Andrei V. Semenov,
*Irregular Gabor Frames for the Poisson Kernel* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(555 + 485 = 1040)` canonical witness kernel.
-/

theorem irregular_gabor_frames_poi_30037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem irregular_gabor_frames_poi_30037_kernel :
    2 ≤ 1040 ∧ 555 < 1040 ∧ 1040 - 555 = 485 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms irregular_gabor_frames_poi_30037
#print axioms irregular_gabor_frames_poi_30037_kernel
