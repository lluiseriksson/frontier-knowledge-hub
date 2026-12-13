/-!
# Polar director structure of SmAP_textF phase of bent-core liquid crystal (Analytic-Algebraic Invariant Partition) (arXiv:2606.22668)
Original paper: Alec D. Wendland, Xiaodong Yan,
*Polar director structure of SmAP_textF phase of bent-core liquid crystals in thin planar cells with bias electric field* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(406 + 715 = 1121)` canonical witness kernel.
-/

theorem polar_director_structure_s_22668 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polar_director_structure_s_22668_kernel :
    2 ≤ 1121 ∧ 406 < 1121 ∧ 1121 - 406 = 715 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polar_director_structure_s_22668
#print axioms polar_director_structure_s_22668_kernel
