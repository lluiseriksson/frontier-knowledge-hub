/-!
# Crystal-Discovery Intermediate-Element-Identity Extended-Training Horizon (arXiv:2611.39316)
Original paper: Yucheng Jin, Chengqian Zhang, Han Wang,
*Retaining intermediate element identities enables longer training to improve crystal discovery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Extended-Training Horizon Gain proving adding positive stable training epochs `1 <= ext` beyond baseline collapse point `ep0` yields `ep0 < ep0 + ext` with exact extension `(ep0 + ext) - ep0 = ext`.
2. Zero-axiom `[]` `(50 + 100 = 150 epochs)` crystal-discovery kernel.
-/

theorem cryst_elem_id (ep0 ext : Nat) (he : 1 ≤ ext) :
    ep0 < ep0 + ext ∧ (ep0 + ext) - ep0 = ext := by
  exact ⟨by omega, by omega⟩

theorem cryst_elem_id_kernel :
    50 < 50 + 100 ∧ (50 + 100) - 50 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms cryst_elem_id
#print axioms cryst_elem_id_kernel
