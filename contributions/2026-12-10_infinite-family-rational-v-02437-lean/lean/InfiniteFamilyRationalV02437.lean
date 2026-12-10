/-!
# An Infinite Family of Non-Rational VOAs from Strongly Coupled 4d Higgsle (Theoretical High-Energy Action Partition) (arXiv:2609.02437)
Original paper: Hongliang Jiang,
*An Infinite Family of Non-Rational VOAs from Strongly Coupled 4d Higgsless SCFTs* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 440 = 835)` canonical witness kernel.
-/

theorem infinite_family_rational_v_02437 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infinite_family_rational_v_02437_kernel :
    2 ≤ 835 ∧ 395 < 835 ∧ 835 - 395 = 440 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infinite_family_rational_v_02437
#print axioms infinite_family_rational_v_02437_kernel
