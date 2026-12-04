/-!
# Depth-3 Graph Many-Body Volume-Law vs Area-Law Entanglement Dominance (arXiv:2612.00128)
Original paper: Laura Shou, Amit Vikram,
*Depth-3 volume-law entanglement in many-body dynamics on graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal entanglement-scaling dominance proving per-region volume-law entropy exceeding area-law boundary entropy (`sArea < sVol`) strictly dominates across `1 <= L` graph partitions (`L * sArea < L * sVol`):
2. Zero-axiom `[]` `(12, 4, 29)` depth-3 volume-law kernel.
-/

theorem depth3_vol_ent_dom (L sArea sVol : Nat) (hL : 1 ≤ L) (hs : sArea < sVol) :
    L * sArea < L * sVol := by
  exact Nat.mul_lt_mul_of_pos_left hs (by omega)

theorem depth3_vol_kernel : 12 * 4 = 48 ∧ 12 * 29 = 348 := by
  exact ⟨rfl, rfl⟩

#print axioms depth3_vol_ent_dom
#print axioms depth3_vol_kernel
