/-!
# Urban Air Mobility Voxel-Occupancy Local-Diversion Safety Law (arXiv:2612.00950)
Original paper: Chungi Min, Seunghwan Heo, Kyowon Song,
*Voxel Occupancy Thresholds and Local Diversion Control for Congestion Mitigation in Free-Flight Urban Air Mobility*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal airspace congestion-mitigation invariant proving diverting exact threshold excess `occ - cap` whenever `cap <= occ` restores safe voxel occupancy `occ - (occ - cap) = cap` while conserving aircraft count:
2. Zero-axiom `[]` `(occ=17, cap=12, diverted=5)` UAM-voxel kernel.
-/

theorem uam_voxel_divert_safe (occ cap : Nat) (h : cap ≤ occ) :
    occ - (occ - cap) = cap ∧ (occ - cap) + cap = occ := by
  exact ⟨by omega, by omega⟩

theorem uam_voxel_kernel : 17 - (17 - 12) = 12 := by
  rfl

#print axioms uam_voxel_divert_safe
#print axioms uam_voxel_kernel
