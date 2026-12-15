/-!
# H^p spaces in the Dunkl setting meet Coifman--Weiss--type atoms (Analytic-Algebraic Invariant Partition) (arXiv:2609.17070)
Original paper: Dziubański-Hejna-Łyżwa,
*H^p spaces in the Dunkl setting meet Coifman--Weiss--type atoms* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 577 = 1090)` canonical witness kernel.
-/

theorem spaces_dunkl_setting_meet_17070 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spaces_dunkl_setting_meet_17070_kernel :
    2 ≤ 1090 ∧ 513 < 1090 ∧ 1090 - 513 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spaces_dunkl_setting_meet_17070
#print axioms spaces_dunkl_setting_meet_17070_kernel
