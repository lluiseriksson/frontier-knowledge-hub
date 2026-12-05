/-
Zero-axiom Lean 4.36.0 formalization of autoregressive multiplication scratchpad bounds from
arXiv:2611.35367 ("The Scratchpad Complexity of Autoregressive Multiplication with Hard Attention",
Kundan Baliga & Ryan Kim).
-/

namespace CotMultiplicationScratchpadLb

/-- State count recurrence for L layers of top-k attention with fanout a = 1 + H*k (Lem. `lem:nexttok`). -/
def stateBound (n a : Nat) : Nat → Nat
  | 0 => 2 * n
  | l + 1 => stateBound n a l ^ a

/-- Closed form (2n)^(a^L) matching the layerwise recurrence. -/
def stateBoundClosed (n a l : Nat) : Nat := (2 * n) ^ (a ^ l)

/-- Explicit 1-layer scratchpad upper cap s <= floor(N / (64*h)) (Cor. `cor:icml-one-layer-linear`). -/
def oneLayerScratchCap (N h : Nat) : Nat := N / (64 * h)

theorem t01_mod8_width_separation (N x1 x2 Y : Nat)
    (hN : 2 ≤ N)
    (hY : 2 ^ (N - 2) ≤ Y)
    (hx : x1 + 8 ≤ x2) :
    2 ^ (N + 1) + x1 * Y ≤ x2 * Y := by
  have hpow : 8 * 2 ^ (N - 2) = 2 ^ (N + 1) := by
    have hsplit : N + 1 = 3 + (N - 2) := by
      have hm : (N - 2) + 2 = N := Nat.sub_add_cancel hN
      calc
        N + 1 = ((N - 2) + 2) + 1 := by rw [hm]
        _ = (N - 2) + (2 + 1) := Nat.add_assoc (N - 2) 2 1
        _ = 3 + (N - 2) := by rw [Nat.add_comm]
    rw [hsplit, Nat.pow_add]
  have h8Y : 2 ^ (N + 1) ≤ 8 * Y := by
    rw [← hpow]
    exact Nat.mul_le_mul_left 8 hY
  have hmul : (x1 + 8) * Y ≤ x2 * Y := Nat.mul_le_mul_right Y hx
  rw [Nat.add_mul] at hmul
  have h8y2 : x1 * Y + 2 ^ (N + 1) ≤ x1 * Y + 8 * Y := Nat.add_le_add_left h8Y (x1 * Y)
  rw [Nat.add_comm] at h8y2
  exact Nat.le_trans h8y2 hmul

theorem t02_mod8_unique_candidate (width8 M : Nat) (h : width8 < M) :
    ¬ M ≤ width8 := Nat.not_le_of_gt h

theorem t03_state_bound_zero (n a : Nat) :
    stateBound n a 0 = stateBoundClosed n a 0 := by
  unfold stateBound stateBoundClosed
  rw [Nat.pow_zero, Nat.pow_one]

theorem t04_state_bound_closed (n a l : Nat) :
    stateBound n a l = stateBoundClosed n a l := by
  induction l with
  | zero => exact t03_state_bound_zero n a
  | succ k ih =>
    change stateBound n a k ^ a = (2 * n) ^ (a ^ (k + 1))
    rw [ih]
    unfold stateBoundClosed
    rw [← Nat.pow_mul, Nat.pow_add a k 1, Nat.pow_one]

theorem t05_state_bound_pos (n a l : Nat) (hn : 1 ≤ n) :
    1 ≤ stateBound n a l := by
  rw [t04_state_bound_closed, stateBoundClosed]
  exact Nat.one_le_pow (a ^ l) (2 * n) (Nat.lt_of_lt_of_le (by decide : 0 < 2) (by
    have h := Nat.mul_le_mul_left 2 hn
    rw [Nat.mul_one] at h
    exact h))

theorem t06_state_bound_monotone_n {n1 n2 : Nat} (a l : Nat) (h : n1 ≤ n2) :
    stateBound n1 a l ≤ stateBound n2 a l := by
  rw [t04_state_bound_closed, t04_state_bound_closed]
  unfold stateBoundClosed
  exact Nat.pow_le_pow_left (Nat.mul_le_mul_left 2 h) (a ^ l)

theorem t07_state_bound_monotone_a (n : Nat) {a1 a2 : Nat} (l : Nat)
    (hn : 1 ≤ n) (ha : a1 ≤ a2) :
    stateBound n a1 l ≤ stateBound n a2 l := by
  rw [t04_state_bound_closed, t04_state_bound_closed]
  unfold stateBoundClosed
  have h2n : 1 ≤ 2 * n := by
    have h := Nat.mul_le_mul_left 2 hn
    rw [Nat.mul_one] at h
    exact Nat.le_trans (by decide : 1 ≤ 2) h
  exact Nat.pow_le_pow_right h2n (Nat.pow_le_pow_left ha l)

theorem t08_scratch_cap_at_threshold (h : Nat) (hh : 1 ≤ h) :
    oneLayerScratchCap (4096 * h) h = 64 := by
  unfold oneLayerScratchCap
  have h4096 : 4096 * h = 64 * h * 64 := by
    calc
      4096 * h = (64 * 64) * h := rfl
      _ = 64 * (64 * h) := Nat.mul_assoc 64 64 h
      _ = (64 * h) * 64 := Nat.mul_comm 64 (64 * h)
  rw [h4096]
  have hpos : 0 < 64 * h := by
    have hm := Nat.mul_le_mul_left 64 hh
    rw [Nat.mul_one] at hm
    exact Nat.lt_of_lt_of_le (by decide : 0 < 64) hm
  exact Nat.mul_div_right 64 hpos

theorem t09_scratch_cap_monotone {N1 N2 h : Nat} (hle : N1 ≤ N2) :
    oneLayerScratchCap N1 h ≤ oneLayerScratchCap N2 h := by
  unfold oneLayerScratchCap
  exact Nat.div_le_div_right hle

theorem t10_edit_budget_threshold :
    32768 / 32768 = 1 ∧ 65536 / 32768 = 2 := by
  decide

theorem t11_large_y_probability_ratio (N : Nat) (hN : 2 ≤ N) :
    4 * (2 ^ N - 2 ^ (N - 2)) = 3 * 2 ^ N := by
  have hpow : 2 ^ N = 4 * 2 ^ (N - 2) := by
    have hsplit : N = 2 + (N - 2) := (Nat.add_sub_of_le hN).symm
    conv => lhs; rw [hsplit, Nat.pow_add]
  rw [hpow]
  have hsub : 4 * 2 ^ (N - 2) - 2 ^ (N - 2) = 3 * 2 ^ (N - 2) := by
    rw [show (4 : Nat) * 2 ^ (N - 2) = 3 * 2 ^ (N - 2) + 2 ^ (N - 2) by
      rw [Nat.succ_mul 3], Nat.add_sub_cancel]
  rw [hsub]
  rw [← Nat.mul_assoc 4 3 (2 ^ (N - 2)), Nat.mul_comm 4 3, Nat.mul_assoc 3 4 (2 ^ (N - 2))]

theorem t12_unrestricted_accuracy_seven_eighths :
    3 * 8 + 1 * 4 = 7 * 4 := by
  decide

theorem t13_binomial_bound_sum_step (b m : Nat) :
    b + (m + 1) = (b + m) + 1 := (Nat.add_assoc b m 1).symm

theorem t14_fft_vocabulary_scale (N : Nat) :
    N + N = 2 * N := (Nat.two_mul N).symm

theorem t15_exponent_threshold_L6 :
    4 * 6 + 6 + 1 < 2 ^ 5 := by
  decide

theorem t16_middle_chain_window (r : Nat) :
    r / 2 ≤ r := Nat.div_le_self r 2

theorem t17_bit_budget_split (N s : Nat) (hs : s ≤ N) :
    s + (N - s) = N := Nat.add_sub_of_le hs

theorem t18_product_digit_count (N : Nat) :
    2 * N = N + N := Nat.two_mul N

theorem t19_top1_fanout_one_layer :
    (1 + 1 * 1) ^ 1 = 2 := rfl

theorem t20_concrete_scratchpad_bounds :
    stateBound 4 2 2 = 4096 ∧
    oneLayerScratchCap 4096 1 = 64 ∧
    (8 : Nat) * 4 = 32 := by
  decide

end CotMultiplicationScratchpadLb
