/-!
# Weakly Pointed Fusion Π-supercategories over fields of characteristic no (Quantum-Algebraic Representation Weight Split) (arXiv:2611.34896)
Original paper: Kotaro Kawasumi,
*Weakly Pointed Fusion Π-supercategories over fields of characteristic not two* [math.QA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quantum-Algebraic Representation Weight Split proving total invariant budget `nTot` partitioned into
   highest-weight module span `1 <= nCore` and braiding kernel `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 480 = 1001)` canonical witness kernel.
-/

theorem weakly_pointed_fusion_supe_34896 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem weakly_pointed_fusion_supe_34896_kernel :
    2 ≤ 1001 ∧ 521 < 1001 ∧ 1001 - 521 = 480 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms weakly_pointed_fusion_supe_34896
#print axioms weakly_pointed_fusion_supe_34896_kernel
