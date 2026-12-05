/-!
# Object-Centric Video Reasoning Foreground-vs-Background Token Pruning (arXiv:2612.06293)
Original paper: Saman Motamed, Minghao Chen, Luc Van Gool, Iro Laina,
*Not All Tokens Are Worth Seeing: The Role of Background Tokens in Object-Centric Video Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Background-Token Pruning Savings proving keeping `kFg < nTot` object-centric tokens per frame across `F >= 1` video frames strictly cuts visual sequence tokens `F * kFg < F * nTot` by exact discarded background tokens `F * (nTot - kFg)`:
2. Zero-axiom `[]` `(16 * 48 + 16 * 208 = 16 * 256)` object-centric video kernel.
-/

theorem bg_tok_obj_vid (F kFg nTot : Nat) (hF : 1 ≤ F) (hK : kFg < nTot) :
    F * kFg < F * nTot ∧ F * kFg + F * (nTot - kFg) = F * nTot := by
  have h1 : F * kFg < F * nTot := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : F * kFg + F * (nTot - kFg) = F * nTot := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem bg_tok_obj_vid_kernel : 16 * 48 < 16 * 256 ∧ 16 * 48 + 16 * (256 - 48) = 16 * 256 := by
  exact ⟨by decide, rfl⟩

#print axioms bg_tok_obj_vid
#print axioms bg_tok_obj_vid_kernel
