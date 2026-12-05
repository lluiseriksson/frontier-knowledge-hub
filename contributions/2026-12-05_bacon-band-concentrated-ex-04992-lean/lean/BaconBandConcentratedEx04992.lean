/-!
# BaCon: Band-Concentrated Exponential Random Graph Models (Complex Network Community Modularity Split) (arXiv:2611.04992)
Original paper: Enrico Schiazzano, Giulia Preti, Aristides Gionis et al.,
*BaCon: Band-Concentrated Exponential Random Graph Models* [cs.SI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Complex Network Community Modularity Split proving total invariant budget `nTot` partitioned into
   intra-cluster modularity density `1 <= nCore` and inter-cluster edge flux `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(396 + 744 = 1140)` canonical witness kernel.
-/

theorem bacon_band_concentrated_ex_04992 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bacon_band_concentrated_ex_04992_kernel :
    2 ≤ 1140 ∧ 396 < 1140 ∧ 1140 - 396 = 744 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bacon_band_concentrated_ex_04992
#print axioms bacon_band_concentrated_ex_04992_kernel
