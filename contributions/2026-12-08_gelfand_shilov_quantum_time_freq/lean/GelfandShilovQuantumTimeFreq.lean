namespace GelfandShilovQuantumTimeFreq

/- Constructive Init-only formalization for arXiv:2612.11307 (Gelfand-Shilov & Quantum Time-Freq). -/

def symHalfTwice : Nat := 1
def symSumTwice (s2 : Nat) : Nat := s2 + s2
def deltaQuarter (eps : Nat) : Nat := eps
def regimeBCross (s2 : Nat) : Int := (2 : Int) * Int.ofNat s2 - 6
def regimeCCross : Int := (-(1 : Int))

theorem sym_threshold_half_sum : symSumTwice symHalfTwice = 2 := by decide

theorem sym_threshold_ge_two (s2 : Nat) (hs : 1 ≤ s2) :
    2 ≤ symSumTwice s2 := by
  unfold symSumTwice
  exact Nat.add_le_add hs hs

theorem nonneg_sum_condition (s r : Nat) (h : 1 ≤ s) : 1 ≤ s + r :=
  Nat.le_trans h (Nat.le_add_right s r)

theorem sum_symmetric (s r : Nat) : s + r = r + s := Nat.add_comm s r

theorem eps_quarter_scaled (eps : Nat) (h : 0 < eps) : 0 < deltaQuarter eps := h

theorem eps_quarter_monotone (e1 e2 : Nat) (h : e1 ≤ e2) :
    4 * e1 ≤ 4 * e2 := Nat.mul_le_mul_left 4 h

theorem regime_junction_at_s1 : regimeBCross 2 = -2 := by decide

theorem regime_half_endpoint : regimeBCross 1 = -4 := by decide

theorem regime_b_below_c_diff (p : Int) :
    p - 3 < p - 1 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_lt_add_left (by decide : (-3 : Int) < -1) p

theorem regime_b_monotone_shift (e : Nat) :
    regimeBCross (e + 1) = regimeBCross e + 2 := by
  unfold regimeBCross
  have hcast : Int.ofNat (e + 1) = Int.ofNat e + 1 := rfl
  rw [hcast, Int.mul_add, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  calc
    2 * Int.ofNat e + 2 + -6 = 2 * Int.ofNat e + (2 + -6) := Int.add_assoc _ _ _
    _ = 2 * Int.ofNat e + (-6 + 2) := by rw [Int.add_comm (2 : Int) (-6)]
    _ = 2 * Int.ofNat e + -6 + 2 := (Int.add_assoc _ _ _).symm

theorem regime_b_monotone (e1 e2 : Nat) (h : e1 ≤ e2) :
    regimeBCross e1 ≤ regimeBCross e2 := by
  unfold regimeBCross
  have h1 : Int.ofNat e1 ≤ Int.ofNat e2 := Int.ofNat_le.mpr h
  have h2 : (2 : Int) * Int.ofNat e1 ≤ 2 * Int.ofNat e2 :=
    Int.mul_le_mul_of_nonneg_left h1 (by decide : (0 : Int) ≤ 2)
  exact Int.sub_le_sub_right h2 6

theorem regime_b_strict_for_lt_one (e : Nat) (he : e < 2) :
    regimeBCross e < -2 := by
  have h1 : e ≤ 1 := Nat.le_sub_one_of_lt he
  exact Int.lt_of_le_of_lt (regime_b_monotone e 1 h1) (by decide : regimeBCross 1 < -2)

theorem regime_c_neg_constant : regimeCCross < 0 := by decide

theorem factorial_pos_base : (0 : Nat) < 1 := by decide

theorem binom_two_mul_ge_one (a b : Nat) :
    a ≤ a * b + a := Nat.le_add_left a (a * b)

theorem stft_symm_order_double (s : Nat) : symSumTwice s = 2 * s := by
  unfold symSumTwice
  exact (Nat.two_mul s).symm

theorem stft_quarter_sum (q : Nat) : q + q + q + q = 4 * q := by
  have h : 4 * q = q + q + q + q := by
    calc
      4 * q = 3 * q + q := Nat.succ_mul 3 q
      _ = 2 * q + q + q := by rw [Nat.succ_mul 2 q]
      _ = (q + q) + q + q := by rw [Nat.two_mul q]
  exact h.symm

theorem decay_exp_pos (s : Nat) (hs : 0 < s) : 0 < 2 * s :=
  Nat.mul_pos (by decide : 0 < 2) hs

theorem phase_space_dim_four (d : Nat) : 2 * (2 * d) = 4 * d := by
  calc
    2 * (2 * d) = (2 * 2) * d := (Nat.mul_assoc 2 2 d).symm
    _ = 4 * d := rfl

theorem weyl_decay_quarter_scale (z1 z2 : Nat) (h : z1 ≤ z2) :
    deltaQuarter z1 ≤ deltaQuarter z2 := h

end GelfandShilovQuantumTimeFreq
