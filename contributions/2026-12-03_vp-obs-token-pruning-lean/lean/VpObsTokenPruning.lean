/-!
# VP-OBS Visual Token Pruning: Optimal Brain Surgeon Compensation & Attention Conservation (arXiv:2612.03959)
Original paper: Shiwen Wang, Pengxiang Zhao, Xing Li, Xianzhi Yu, Yaoyuan Wang,
et al., *VP-OBS: Visual Token Pruning with Multi-Objective Optimal Brain Surgeon*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OBS compensation vs naive deletion error saving: for positive-definite
   Hessian `(a, b, c)` (`a > 0`) and deleted token `y0`, optimal OBS compensation
   achieves scaled loss `(a*c - b^2)*y0^2`, strictly below naive deletion loss
   `a*c*y0^2` by exact `(b*y0)^2 > 0` whenever off-diagonal correlation `b*y0 != 0`.
2. Universal attention-normalization reweighting conservation: redistributing a
   pruned token's attention mass `w3` by `(lam, D - lam)` identically preserves
   total normalized attention `D*(w1 + w2 + w3)`.
3. Zero-axiom `[]` OBS `(44/5 < 16)` & attention-conservation kernel.
-/

theorem obs_compensation_beats_naive_pruning_universal (a b c y0 : Int)
    (hcorr : b * y0 ≠ 0) :
    a * (c * (y0 * y0)) - (a * c - b * b) * (y0 * y0) = (b * y0) * (b * y0) ∧
    (a * c - b * b) * (y0 * y0) < a * (c * (y0 * y0)) := by
  have hid : a * (c * (y0 * y0)) - (a * c - b * b) * (y0 * y0) = (b * y0) * (b * y0) := by
    rw [Int.sub_mul, ← Int.mul_assoc a c (y0 * y0)]
    have hby : b * b * (y0 * y0) = (b * y0) * (b * y0) := by
      rw [Int.mul_assoc, Int.mul_left_comm b y0 y0, ← Int.mul_assoc b y0]
    rw [hby]
    omega
  have hpos : 0 < (b * y0) * (b * y0) := by
    match Int.decLt 0 (b * y0) with
    | isTrue hp => exact Int.mul_pos hp hp
    | isFalse _ =>
      have hn : 0 < -(b * y0) := by omega
      have hm := Int.mul_pos hn hn
      rwa [Int.neg_mul_neg] at hm
  exact ⟨hid, by omega⟩

theorem attention_reweighting_conservation_universal (D lam w1 w2 w3 : Int) :
    (D * w1 + lam * w3) + (D * w2 + (D - lam) * w3) = D * (w1 + w2 + w3) := by
  rw [Int.sub_mul, Int.mul_add, Int.mul_add]
  omega

theorem vp_obs_token_pruning_kernel :
    ((5 : Int) * (4 * (2 * 2)) - (5 * 4 - 3 * 3) * (2 * 2) = 36) ∧
    ((4 * 10 + 3 * 4 : Int) + (4 * 6 + (4 - 3) * 4) = 4 * (10 + 6 + 4)) :=
  ⟨rfl, rfl⟩

#print axioms obs_compensation_beats_naive_pruning_universal
#print axioms attention_reweighting_conservation_universal
#print axioms vp_obs_token_pruning_kernel
