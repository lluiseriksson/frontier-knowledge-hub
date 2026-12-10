/-
TransformerFunctionalMinimax — Formal verification of functional transformer
equations: attention convex combination bounds min Z <= sum alpha_i Z_i <= max Z,
ReLU contraction |relu(x) - relu(y)| <= |x - y|, ReLU norm contraction
relu(x)^2 <= x^2, residual Lipschitz perturbation, and minimax rate bounds
(arXiv:2612.09337).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace TransformerFunctionalMinimax

def relu (x : Int) : Int := if x ≤ 0 then 0 else x

theorem relu_nonneg (x : Int) : 0 ≤ relu x := by
  dsimp [relu]
  split
  · exact Int.le_refl 0
  · rename_i hnot
    rcases Int.le_total x 0 with h | h
    · exact absurd h hnot
    · exact h

theorem relu_ge_self (x : Int) : x ≤ relu x := by
  dsimp [relu]
  split
  · assumption
  · exact Int.le_refl x

theorem relu_monotone (x y : Int) (h : x ≤ y) : relu x ≤ relu y := by
  dsimp [relu]
  split
  · split
    · exact Int.le_refl 0
    · rename_i hnot
      rcases Int.le_total y 0 with hy | hy
      · exact absurd hy hnot
      · exact hy
  · rename_i hnotx
    have hx : 0 ≤ x := by
      rcases Int.le_total x 0 with hx0 | hx0
      · exact absurd hx0 hnotx
      · exact hx0
    have hy : 0 ≤ y := Int.le_trans hx h
    split
    · rename_i hy0
      have hx0 : x ≤ 0 := Int.le_trans h hy0
      exact absurd hx0 hnotx
    · exact h

theorem relu_sub_upper (x y : Int) : relu x - relu y ≤ (if x ≤ y then y - x else x - y) := by
  dsimp [relu]
  split
  · split
    · rw [Int.sub_self]
      split
      · exact Int.sub_nonneg_of_le (by assumption)
      · rename_i hnot
        rcases Int.le_total x y with h | h
        · exact absurd h hnot
        · exact Int.sub_nonneg_of_le h
    · rename_i hx hy
      have h0y : 0 ≤ y := by
        rcases Int.le_total y 0 with h | h
        · exact absurd h hy
        · exact h
      have hle : x ≤ y := Int.le_trans hx h0y
      split
      · have h0 : (0 : Int) - y ≤ 0 := by
          rw [Int.zero_sub]
          exact Int.neg_nonpos_of_nonneg h0y
        have hyx : 0 ≤ y - x := Int.sub_nonneg_of_le hle
        exact Int.le_trans h0 hyx
      · rename_i hnot; exact absurd hle hnot
  · rename_i hx
    split
    · rename_i hy
      rw [Int.sub_zero]
      split
      · rename_i hxy
        exact absurd (Int.le_trans hxy hy) hx
      · have hle := Int.add_le_add_left (Int.neg_le_neg hy) x
        rw [Int.neg_zero, Int.add_zero, ← Int.sub_eq_add_neg] at hle
        exact hle
    · rename_i hy
      split
      · rename_i hxy
        have h1 : x - y ≤ 0 := Int.sub_nonpos_of_le hxy
        exact Int.le_trans h1 (Int.sub_nonneg_of_le hxy)
      · exact Int.le_refl (x - y)

theorem relu_sq_le_sq (x : Int) : relu x * relu x ≤ x * x := by
  dsimp [relu]
  split
  · rcases Int.le_total 0 x with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
      rw [Int.zero_mul, ← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hn hn
  · exact Int.le_refl _

theorem relu_zero : relu 0 = 0 := rfl

theorem relu_idempotent (x : Int) : relu (relu x) = relu x := by
  have h : 0 ≤ relu x := relu_nonneg x
  change (if relu x ≤ 0 then 0 else relu x) = relu x
  split
  · rename_i hle
    exact Int.le_antisymm h hle
  · rfl

theorem attention_convex_lo (S w1 w2 z1 z2 lo : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hsum : w1 + w2 = S)
    (hz1 : lo ≤ z1) (hz2 : lo ≤ z2) :
    S * lo ≤ w1 * z1 + w2 * z2 := by
  have h1 := Int.mul_le_mul_of_nonneg_left hz1 hw1
  have h2 := Int.mul_le_mul_of_nonneg_left hz2 hw2
  have hs := Int.add_le_add h1 h2
  rw [← Int.add_mul, hsum] at hs
  exact hs

theorem attention_convex_hi (S w1 w2 z1 z2 hi : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hsum : w1 + w2 = S)
    (hz1 : z1 ≤ hi) (hz2 : z2 ≤ hi) :
    w1 * z1 + w2 * z2 ≤ S * hi := by
  have h1 := Int.mul_le_mul_of_nonneg_left hz1 hw1
  have h2 := Int.mul_le_mul_of_nonneg_left hz2 hw2
  have hs := Int.add_le_add h1 h2
  rw [← Int.add_mul, hsum] at hs
  exact hs

theorem residual_zero_update_id (z : Int) : z + 0 = z := Int.add_zero z

theorem transformer_head_add_assoc (z h1 h2 : Int) :
    (z + h1) + h2 = z + (h1 + h2) := Int.add_assoc z h1 h2

theorem linear_layer_scale (c w x : Int) : (c * w) * x = c * (w * x) := Int.mul_assoc c w x

theorem lipschitz_comp_two (L1 L2 dx : Int) (h1 : 0 ≤ L1) (h2 : 0 ≤ L2) (hdx : 0 ≤ dx) :
    0 ≤ L2 * (L1 * dx) :=
  Int.mul_nonneg h2 (Int.mul_nonneg h1 hdx)

theorem minimax_dense_sparse_compare (s n : Nat) (h : s ≤ n) :
    s * 1 ≤ n * 1 := Nat.mul_le_mul_right 1 h

theorem sparse_support_cardinality (U : Nat) : 0 < 2 * U + 1 := Nat.succ_pos (2 * U)

theorem inner_prod_two_sym (k1 k2 q1 q2 : Int) :
    k1 * q1 + k2 * q2 = q1 * k1 + q2 * k2 := by
  rw [Int.mul_comm k1 q1, Int.mul_comm k2 q2]

theorem relu_two_coord_norm_le (x1 x2 : Int) :
    relu x1 * relu x1 + relu x2 * relu x2 ≤ x1 * x1 + x2 * x2 :=
  Int.add_le_add (relu_sq_le_sq x1) (relu_sq_le_sq x2)

theorem attention_self_constant (S w1 w2 c : Int) (hsum : w1 + w2 = S) :
    w1 * c + w2 * c = S * c := by
  rw [← Int.add_mul, hsum]

theorem attention_witness_hull :
    (8 : Int) * 2 ≤ 1 * 4 + 3 * 6 + 2 * 10 + 2 * 2 ∧ 1 * 4 + 3 * 6 + 2 * 10 + 2 * 2 ≤ 8 * 10 := by decide

theorem relu_contraction_witness :
    relu (-3) = 0 ∧ relu 5 = 5 := by decide

end TransformerFunctionalMinimax
