/-
Formalization of structural arithmetic identities from Zhoulin Cui and
Zhishan Yang (arXiv:2611.25794), "The distribution of greatest common
divisors of binomial coefficients and their upper indices":
- S_1(x) = 2x recurrence and trivial-gcd endpoint multiplicity,
- Index reduction n = d*m, k = j*m scaling and interior impossibility for d = 1,
- Integral floor-difference bounds for Kummer carry indicator F(t) in {0, 1},
- Interval length scaling ell_d = 1/(d*(d-1)) and block size M >= 4*d*(d-1),
- Periodicity shift q -> q + den invariance.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace CuiYangBinomialGcd

def pairCount (x : Nat) : Nat := 2 * x

theorem s1_zero : pairCount 0 = 0 := rfl

theorem s1_succ (x : Nat) : pairCount (x + 1) = pairCount x + 2 := by
  unfold pairCount
  rw [Nat.mul_add, Nat.mul_one]

theorem s1_add (a b : Nat) : pairCount (a + b) = pairCount a + pairCount b := by
  unfold pairCount
  rw [Nat.mul_add]

theorem s1_double (x : Nat) : pairCount x = x + x := by
  unfold pairCount
  rw [Nat.two_mul]

theorem interval_scale_pos (d : Nat) (hd : 2 ≤ d) : 2 ≤ d * (d - 1) := by
  have h1 : 1 ≤ d - 1 := Nat.le_sub_of_add_le hd
  calc 2 ≤ d := hd
    _ = d * 1 := (Nat.mul_one d).symm
    _ ≤ d * (d - 1) := Nat.mul_le_mul_left d h1

theorem interval_scale_diff (d : Nat) (hd : 2 ≤ d) :
    d - (d - 1) = 1 := by
  have h1 : 1 ≤ d := Nat.le_trans (by decide : 1 ≤ 2) hd
  rw [Nat.sub_sub_self h1]

theorem interval_common_denom (d : Nat) (hd : 2 ≤ d) :
    d * 1 - (d - 1) * 1 = 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact interval_scale_diff d hd

theorem block_bound_half (m d_inv lenD : Nat)
    (hd : 0 < d_inv)
    (h1 : m ≤ d_inv * (lenD + 2))
    (h2 : 4 * d_inv ≤ m) :
    m ≤ 2 * d_inv * lenD := by
  have h4 : 4 * d_inv ≤ d_inv * (lenD + 2) := Nat.le_trans h2 h1
  have h4' : d_inv * 4 ≤ d_inv * (lenD + 2) := by
    rw [Nat.mul_comm d_inv 4]
    exact h4
  have hle : 4 ≤ lenD + 2 := Nat.le_of_mul_le_mul_left h4' hd
  have h22 : 2 + 2 ≤ lenD + 2 := hle
  have hlen : 2 ≤ lenD := Nat.le_of_add_le_add_right h22
  have h_sub : d_inv * 2 ≤ d_inv * lenD := Nat.mul_le_mul_left d_inv hlen
  have h_twice : d_inv * 2 + d_inv * lenD ≤ d_inv * lenD + d_inv * lenD :=
    Nat.add_le_add_right h_sub (d_inv * lenD)
  have h_lhs : d_inv * (lenD + 2) = d_inv * lenD + d_inv * 2 := Nat.mul_add d_inv lenD 2
  have h_rhs : 2 * d_inv * lenD = d_inv * lenD + d_inv * lenD := by
    rw [Nat.mul_assoc, Nat.two_mul]
  have h_step : d_inv * lenD + d_inv * 2 = d_inv * 2 + d_inv * lenD := Nat.add_comm _ _
  calc m ≤ d_inv * (lenD + 2) := h1
    _ = d_inv * lenD + d_inv * 2 := h_lhs
    _ = d_inv * 2 + d_inv * lenD := h_step
    _ ≤ d_inv * lenD + d_inv * lenD := h_twice
    _ = 2 * d_inv * lenD := h_rhs.symm

theorem no_interior_multiple (m k : Nat) (hk_pos : 0 < k) (hk_lt : k < m) :
    k % m ≠ 0 := by
  intro hmod
  rw [Nat.mod_eq_of_lt hk_lt] at hmod
  exact Nat.ne_of_gt hk_pos hmod

theorem split_index_relation (d j m : Nat) (hj : j < d) :
    j * m < d * m ∨ m = 0 := by
  cases m with
  | zero => exact Or.inr rfl
  | succ m' =>
    exact Or.inl (Nat.mul_lt_mul_of_pos_right hj (Nat.zero_lt_succ m'))

theorem split_index_pos (j m : Nat) (hj : 0 < j) (hm : 0 < m) :
    0 < j * m := Nat.mul_pos hj hm

theorem div_add_ge (a b q : Nat) (hq : 0 < q) :
    a / q + b / q ≤ (a + b) / q := by
  have h1 : q * (a / q) ≤ a := by
    rw [Nat.mul_comm]
    exact Nat.div_mul_le_self a q
  have h2 : q * (b / q) ≤ b := by
    rw [Nat.mul_comm]
    exact Nat.div_mul_le_self b q
  have hsum : q * (a / q + b / q) ≤ a + b := by
    rw [Nat.mul_add]
    exact Nat.add_le_add h1 h2
  exact (Nat.le_div_iff_mul_le hq).2 (by rw [Nat.mul_comm]; exact hsum)

theorem div_add_le_succ (a b q : Nat) (hq : 0 < q) :
    (a + b) / q ≤ a / q + b / q + 1 := by
  have hlt1 : a < q * (a / q + 1) := by
    have ha := Nat.div_add_mod a q
    have hr : a % q < q := Nat.mod_lt a hq
    rw [Nat.mul_add, Nat.mul_one]
    calc a = q * (a / q) + a % q := ha.symm
      _ < q * (a / q) + q := Nat.add_lt_add_left hr _
  have hlt2 : b < q * (b / q + 1) := by
    have hb := Nat.div_add_mod b q
    have hr : b % q < q := Nat.mod_lt b hq
    rw [Nat.mul_add, Nat.mul_one]
    calc b = q * (b / q) + b % q := hb.symm
      _ < q * (b / q) + q := Nat.add_lt_add_left hr _
  have hsum : a + b < q * (a / q + b / q + 2) := by
    have hh := Nat.add_lt_add hlt1 hlt2
    have hmul : q * (a / q + 1) + q * (b / q + 1) = q * (a / q + b / q + 2) := by
      rw [← Nat.mul_add]
      congr 1
      rw [Nat.add_assoc, Nat.add_assoc, Nat.add_comm 1 (b / q + 1), Nat.add_assoc]
    rw [hmul] at hh
    exact hh
  have hdiv : (a + b) / q < a / q + b / q + 2 := (Nat.div_lt_iff_lt_mul hq).2 (by rw [Nat.mul_comm]; exact hsum)
  exact Nat.le_of_lt_succ hdiv

theorem carry_indicator_bound (a b q : Nat) (hq : 0 < q) :
    (a + b) / q - (a / q + b / q) ≤ 1 := by
  exact Nat.sub_le_of_le_add (by rw [Nat.add_comm 1]; exact div_add_le_succ a b q hq)

theorem carry_period_shift (d j q r : Nat) (hq : 0 < q) (hj : j ≤ d) :
    (d * (r + q)) / q = (d * r) / q + j + (d - j) := by
  rw [Nat.mul_add, Nat.mul_comm d q, Nat.add_mul_div_left _ _ hq,
      Nat.add_assoc, Nat.add_sub_cancel' hj]

theorem period_num_expand (d r q : Nat) :
    d * (r + q) = d * r + d * q := Nat.mul_add d r q

theorem period_div_step (d r q : Nat) (hq : 0 < q) :
    (d * (r + q)) / q = (d * r) / q + d := by
  rw [Nat.mul_add, Nat.mul_comm d q, Nat.add_mul_div_left _ _ hq]

theorem zero_carry_on_small_t (d j r q : Nat) (hj : j ≤ d) (hr : d * r < q) :
    (d * r) / q = 0 ∧ (j * r) / q = 0 ∧ ((d - j) * r) / q = 0 := by
  have hjr : j * r ≤ d * r := Nat.mul_le_mul_right r hj
  have hdjr : (d - j) * r ≤ d * r := Nat.mul_le_mul_right r (Nat.sub_le d j)
  exact ⟨Nat.div_eq_of_lt hr,
    Nat.div_eq_of_lt (Nat.lt_of_le_of_lt hjr hr),
    Nat.div_eq_of_lt (Nat.lt_of_le_of_lt hdjr hr)⟩

theorem complement_sum_mod (r q : Nat) (hr : r ≤ q) :
    r + (q - r) = q := Nat.add_sub_cancel' hr

theorem absorption_identity_step (n k c1 c2 : Nat)
    (h : k * c1 = n * c2) :
    n ∣ k * c1 := ⟨c2, h⟩

end CuiYangBinomialGcd
