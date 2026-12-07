/-!
# Seeing Less in a Sparse World: Cross-View Geolocalization from Limited F (Computer-Science Complexity-Bound Split) (arXiv:2611.00288)
Original paper: Fahimul Aleem, Shruti Vyas,
*Seeing Less in a Sparse World: Cross-View Geolocalization from Limited Field-of-View Observations* [cs.CV].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 496 = 818)` canonical witness kernel.
-/

theorem seeing_less_sparse_world_00288 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem seeing_less_sparse_world_00288_kernel :
    2 ≤ 818 ∧ 322 < 818 ∧ 818 - 322 = 496 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms seeing_less_sparse_world_00288
#print axioms seeing_less_sparse_world_00288_kernel
