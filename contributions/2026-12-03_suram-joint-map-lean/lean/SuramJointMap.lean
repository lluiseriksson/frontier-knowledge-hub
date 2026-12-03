/-!
# `SURaM` Simultaneous Urban & Radio Mapping: Single-Pass Acquisition Savings (arXiv:2612.02258)
Original paper: Haifeng Jia, Daqian Ding, Tianxin Wang, Jianing Huang, Xingyuan Ding, and Jishan Ge,
*SURaM: Simultaneous Urban and Radio Mapping with Commodity Smartphones*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal simultaneous urban+radio survey savings theorem (`0 < tu`, `0 < tr`):
   proves joint single-pass duration `max tu tr` is STRICTLY shorter than separate urban and RF
   drives `tu + tr`, saving EXACT `min tu tr` survey time!
2. Zero-axiom `[]` `(tu = 60 min, tr = 45 min -> joint 60 < separate 105, 45 min saved)` kernel.
-/

theorem suram_simultaneous_mapping_savings_universal (tu tr : Nat)
    (hu : 0 < tu) (hr : 0 < tr) :
    max tu tr < tu + tr ∧ (tu + tr) - max tu tr = min tu tr := by
  rcases Nat.le_total tu tr with h | h
  · rw [Nat.max_eq_right h, Nat.min_eq_left h]
    exact ⟨by omega, by omega⟩
  · rw [Nat.max_eq_left h, Nat.min_eq_right h]
    exact ⟨by omega, by omega⟩

theorem suram_joint_map_kernel :
    (max 60 45 < 60 + 45) ∧ ((60 + 45) - max 60 45 = min 60 45) :=
  ⟨by decide, rfl⟩

#print axioms suram_simultaneous_mapping_savings_universal
#print axioms suram_joint_map_kernel
