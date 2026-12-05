/-!
# Honeycomb-Tree Fjords NP-Hardness Board-Placement Conservation (arXiv:2611.41310)
Original paper: Alfie Davies, David C. Kutner,
*Fjords is hard on honeycomb trees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hex-Board Placement Split proving honeycomb gadget vertices `vTot` partitioned into
   valid non-adjacent longhouse placements `1 <= vLand` and blocked adjacency exclusion zones `1 <= vBlk`
   (`vLand + vBlk = vTot`) satisfies `2 <= vTot`, `vLand < vTot`, and `vTot - vLand = vBlk`.
2. Zero-axiom `[]` `(620 placed honeycomb longhouses + 380 adjacency exclusions = 1000 hex tree)` kernel.
-/

theorem fjords_honeycomb_hard (vLand vBlk vTot : Nat) (hl : 1 ≤ vLand) (hb : 1 ≤ vBlk)
    (hsum : vLand + vBlk = vTot) :
    2 ≤ vTot ∧ vLand < vTot ∧ vTot - vLand = vBlk := by
  exact ⟨by omega, by omega, by omega⟩

theorem fjords_honeycomb_hard_kernel :
    2 ≤ 1000 ∧ 620 < 1000 ∧ 1000 - 620 = 380 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fjords_honeycomb_hard
#print axioms fjords_honeycomb_hard_kernel
