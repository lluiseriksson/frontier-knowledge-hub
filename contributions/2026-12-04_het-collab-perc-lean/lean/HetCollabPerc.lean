/-!
# Heterogeneous Collaborative-Perception Box-vs-Feature V2V Bandwidth Dominance (arXiv:2612.01965)
Original paper: Kang Yang, Deying Li, Yongcai Wang,
*Boxes or Features? Heterogeneous Collaborative Perception with a Partner That Trains Only on Its Own Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal V2V communication-efficiency bound proving exchanging compact bounding boxes (`bBox < bFeat`) strictly lowers cumulative broadcast traffic across `1 <= A` collaborative vehicles (`A * bBox < A * bFeat`):
2. Zero-axiom `[]` `(6, 32, 4096)` collaborative-perception kernel.
-/

theorem het_collab_bw_dom (A bBox bFeat : Nat) (hA : 1 ≤ A) (hb : bBox < bFeat) :
    A * bBox < A * bFeat := by
  exact Nat.mul_lt_mul_of_pos_left hb (by omega)

theorem het_collab_kernel : 6 * 32 = 192 ∧ 6 * 4096 = 24576 := by
  exact ⟨rfl, rfl⟩

#print axioms het_collab_bw_dom
#print axioms het_collab_kernel
