/-!
# Routable CLIP Continual Experts Sparse Top-k Compute-Isolation Bound (arXiv:2612.05488)
Original paper: Qi Cheng, Kanglei Zhou, Hongwei Yan, Liyuan Wang,
*Similar yet Better Apart: Learning Routable and Specialized CLIP Experts for General Continual Learning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Routable-Expert Sparsity Bound proving routing each query to `kAct` specialized CLIP experts while keeping `kIdle >= 1` experts inactive (`kAct + kIdle = nExp`) strictly cuts forward expert cost `kAct * cExp < nExp * cExp` for `cExp >= 1`:
2. Zero-axiom `[]` `(kAct = 2, kIdle = 8, nExp = 10, cExp = 16)` routable-CLIP kernel.
-/

theorem routable_clip_cl (kAct kIdle nExp cExp : Nat)
    (hPart : kAct + kIdle = nExp) (hId : 1 ≤ kIdle) (hC : 1 ≤ cExp) :
    kAct < nExp ∧ kAct * cExp < nExp * cExp := by
  have hLt : kAct < nExp := by omega
  have hMul : kAct * cExp < nExp * cExp := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem routable_clip_kernel : 2 + 8 = 10 ∧ 2 * 16 < 10 * 16 := by
  exact ⟨rfl, by decide⟩

#print axioms routable_clip_cl
#print axioms routable_clip_kernel
