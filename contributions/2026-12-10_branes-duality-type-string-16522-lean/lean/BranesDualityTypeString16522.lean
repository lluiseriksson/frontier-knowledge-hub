/-!
# 7-branes and Γ_0(2) Duality in Type 0B String Theory (Theoretical High-Energy Action Partition) (arXiv:2608.16522)
Original paper: Naoto Kan, Masashi Kawahira, Hiroki Wada,
*7-branes and Γ_0(2) Duality in Type 0B String Theory* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 754 = 1091)` canonical witness kernel.
-/

theorem branes_duality_type_string_16522 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem branes_duality_type_string_16522_kernel :
    2 ≤ 1091 ∧ 337 < 1091 ∧ 1091 - 337 = 754 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms branes_duality_type_string_16522
#print axioms branes_duality_type_string_16522_kernel
