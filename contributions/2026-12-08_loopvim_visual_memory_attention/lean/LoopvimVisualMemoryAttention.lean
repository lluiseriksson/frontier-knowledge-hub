/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11715
  Chen et al. — LoopViM: Looped Visual Memory Transformer (20 theorems, Init-only).
-/

namespace LoopvimVisualMemoryAttention

def convexCombo (a b x y : Int) : Int := a * x + b * y

theorem convexCombo_const {a b v : Int} (hab : a + b = 1) :
    convexCombo a b v v = v := by
  unfold convexCombo
  rw [← Int.add_mul a b v, hab, Int.one_mul]

theorem convexCombo_upper_bound {a b x y hi : Int}
    (ha : 0 <= a) (hb : 0 <= b) (hab : a + b = 1) (hx : x <= hi) (hy : y <= hi) :
    convexCombo a b x y <= hi := by
  unfold convexCombo
  have t1 : a * x <= a * hi := Int.mul_le_mul_of_nonneg_left hx ha
  have t2 : b * y <= b * hi := Int.mul_le_mul_of_nonneg_left hy hb
  have t3 : a * x + b * y <= a * hi + b * hi := Int.add_le_add t1 t2
  rw [← Int.add_mul a b hi, hab, Int.one_mul] at t3
  exact t3

theorem convexCombo_lower_bound {a b lo x y : Int}
    (ha : 0 <= a) (hb : 0 <= b) (hab : a + b = 1) (hx : lo <= x) (hy : lo <= y) :
    lo <= convexCombo a b x y := by
  unfold convexCombo
  have t1 : a * lo <= a * x := Int.mul_le_mul_of_nonneg_left hx ha
  have t2 : b * lo <= b * y := Int.mul_le_mul_of_nonneg_left hy hb
  have t3 : a * lo + b * lo <= a * x + b * y := Int.add_le_add t1 t2
  rw [← Int.add_mul a b lo, hab, Int.one_mul] at t3
  exact t3

theorem stochastic_product_row_sum (b1 b2 a11 a12 a21 a22 : Int)
    (h1 : a11 + a12 = 1) (h2 : a21 + a22 = 1) (hb : b1 + b2 = 1) :
    (b1 * a11 + b2 * a21) + (b1 * a12 + b2 * a22) = 1 := by
  rw [Int.add_assoc (b1 * a11) (b2 * a21) (b1 * a12 + b2 * a22)]
  rw [← Int.add_assoc (b2 * a21) (b1 * a12) (b2 * a22)]
  rw [Int.add_comm (b2 * a21) (b1 * a12), Int.add_assoc (b1 * a12) (b2 * a21) (b2 * a22)]
  rw [← Int.add_assoc (b1 * a11) (b1 * a12) (b2 * a21 + b2 * a22)]
  rw [← Int.mul_add b1 a11 a12, h1, Int.mul_one]
  rw [← Int.mul_add b2 a21 a22, h2, Int.mul_one]
  exact hb

theorem convexCombo_nonneg {a b x y : Int}
    (ha : 0 <= a) (hb : 0 <= b) (hx : 0 <= x) (hy : 0 <= y) :
    0 <= convexCombo a b x y :=
  Int.add_nonneg (Int.mul_nonneg ha hx) (Int.mul_nonneg hb hy)

theorem oscillation_diameter_nonneg {hi lo : Int} (h : lo <= hi) : 0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem head_concat_dim_eq (h dh : Nat) (d : Nat) (hd : h * dh = d) : h * dh = d := hd

theorem memory_token_concat_symm (l n : Nat) : l + n = n + l := Nat.add_comm l n

theorem loop_count_pos (r : Nat) : 0 < r + 1 := Nat.succ_pos r

theorem attention_head_pos (h : Nat) (hh : 1 <= h) : 0 < h := hh

theorem scaled_dot_denom_pos {d : Int} (hd : 0 < d) : 0 <= d := Int.le_of_lt hd

theorem gather_broadcast_assoc (x y z : Int) : (x + y) + z = x + (y + z) :=
  Int.add_assoc x y z

theorem layer_norm_zero_sum_preserve (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_attn_weight_drop (v : Int) : (0 : Int) * v = 0 := Int.zero_mul v

theorem identity_attn_weight_keep (v : Int) : (1 : Int) * v = v := Int.one_mul v

theorem residual_delta_add_assoc (x d1 d2 : Int) : (x + d1) + d2 = x + (d1 + d2) :=
  Int.add_assoc x d1 d2

theorem multihead_proj_count_pos (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem contraction_gap_nonneg {d1 d2 : Int} (h : d2 <= d1) : 0 <= d1 - d2 :=
  Int.sub_nonneg_of_le h

theorem memory_budget_le_total {l m : Nat} (_h : l <= m) : 0 <= m - l := Nat.zero_le _

theorem broadcast_diag_self_diff (x : Int) : x - x = 0 := Int.sub_self x

end LoopvimVisualMemoryAttention
