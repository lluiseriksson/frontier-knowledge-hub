/-!
# CoPlan Interactive Floorplan Co-Design Disjoint Room-Area Conservation (arXiv:2612.05197)
Original paper: Mingchen Gao, Tianyou Bai, Zixiang Zhang, Cheng-Lin Liu, Yan-Ming Zhang,
*CoPlan: Interactive Floorplan Co-Design with Structured Spatial Reasoning and Adaptive Memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Floorplan Area Conservation proving disjoint living `aLiv`, bedroom `aBed`, bath `aBath`, and corridor `aCirc` zones tiling total footprint `aTot` satisfy `aLiv + aBed + aBath <= aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc`:
2. Zero-axiom `[]` `(35, 25, 15, 25, 100)` CoPlan floorplan kernel.
-/

theorem coplan_floor_des (aLiv aBed aBath aCirc aTot : Nat)
    (hTile : aLiv + aBed + aBath + aCirc = aTot) :
    aLiv + aBed + aBath ≤ aTot ∧ aTot - (aLiv + aBed + aBath) = aCirc := by
  exact ⟨by omega, by omega⟩

theorem coplan_kernel : 35 + 25 + 15 + 25 = 100 ∧ 100 - (35 + 25 + 15) = 25 := by
  exact ⟨rfl, rfl⟩

#print axioms coplan_floor_des
#print axioms coplan_kernel
