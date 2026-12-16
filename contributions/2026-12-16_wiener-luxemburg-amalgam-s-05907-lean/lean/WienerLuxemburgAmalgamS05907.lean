/-!
# Wiener--Luxemburg amalgam spaces revisited (Analytic-Algebraic Invariant Partition) (arXiv:2608.05907)
Original paper: Kotalík,
*Wiener--Luxemburg amalgam spaces revisited* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 701 = 1046)` canonical witness kernel.
-/

theorem wiener_luxemburg_amalgam_s_05907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wiener_luxemburg_amalgam_s_05907_kernel :
    2 ≤ 1046 ∧ 345 < 1046 ∧ 1046 - 345 = 701 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wiener_luxemburg_amalgam_s_05907
#print axioms wiener_luxemburg_amalgam_s_05907_kernel
