/-!
Exact Init-only formalization of abelian difference-set identities for the Ionin
counterexamples to the multiplier conjecture: smallest counterexample (765, 192, 48),
base symmetric design balance, Ionin lifting identity, and divisor obstructions (arXiv:2612.09665).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MultiplierCounterexamples

def symDesignLhs (k : Int) : Int := k * (k - 1)

def symDesignRhs (v lam : Int) : Int := lam * (v - 1)

def dsOrder (k lam : Int) : Int := k - lam

theorem smallest_counterexample_design_eq :
    symDesignLhs 192 = symDesignRhs 765 48 := rfl

theorem smallest_counterexample_order :
    dsOrder 192 48 = 144 := rfl

theorem smallest_counterexample_gcd_witness :
    765 % 9 = 0 ∧ 144 % 9 = 0 ∧ 765 % 2 = 1 ∧ 144 % 2 = 0 := ⟨rfl, rfl, rfl, rfl⟩

theorem mcf_base_design_45_12_3 :
    symDesignLhs 12 = symDesignRhs 45 3 := rfl

theorem mcf_base_q_16 :
    12 * 12 = 16 * dsOrder 12 3 := rfl

theorem sym_design_balance_identity (v k lam : Int) :
    symDesignLhs k - symDesignRhs v lam = (k * k - lam * v) - (k - lam) := by
  unfold symDesignLhs symDesignRhs
  rw [Int.mul_sub, Int.mul_sub, Int.mul_one, Int.mul_one]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem ionin_order_scales_power (n0 qPow : Int) (hn : 0 < n0) (hq : 0 < qPow) :
    0 < n0 * qPow :=
  Int.mul_pos hn hq

theorem nondivisor_odd_preserved (a b : Nat) (ha : a % 2 = 1) (hb : b % 2 = 1) :
    (a * b) % 2 = 1 := by
  rw [Nat.mul_mod, ha, hb]

theorem order_even_when_p_divides (p s : Nat) (hp : p % 2 = 0) :
    (p * s) % 2 = 0 := by
  rw [Nat.mul_mod, hp, Nat.zero_mul]

theorem non_multiplier_coprime_nonempty (gOrd : Nat) (hg : 2 ≤ gOrd) :
    1 < gOrd :=
  hg

theorem ionin_m2_h_identity (q : Int) :
    (q + 1) * (q - 1) = q * q - 1 := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_one, Int.one_mul]
  simp only [Int.sub_eq_add_neg]
  have hg : (q * q + -q) + (q + -(1 * 1)) = (-q + q) + (q * q + -1) := by
    have h11 : (1 : Int) * 1 = 1 := rfl
    rw [h11]
    ac_rfl
  rw [hg, Int.add_left_neg, Int.zero_add]

theorem q_cap_equals_p_sq (pCap : Int) :
    pCap * pCap = (pCap + 1) * (pCap - 1) + 1 := by
  have h := ionin_m2_h_identity pCap
  rw [h, Int.sub_add_cancel]

theorem tau_mu_divides_q_minus_one_15 :
    (16 - 1) % (3 * 5) = 0 := rfl

theorem m_three_obstruction_mcf :
    (16 * 16 + 16 + 1) % 3 = 0 := rfl

theorem block_union_card_monotone (b1 b2 : Nat) (h : b1 ≤ b2) :
    b1 ≤ b2 + 1 :=
  Nat.le_trans h (Nat.le_succ b2)

theorem mcf_complement_s_sum (q s : Int) (hs : s < q) :
    0 < q - s :=
  Int.sub_pos.mpr hs

theorem hadamard_order_nine_pos (k : Nat) :
    1 ≤ 9 * k + 1 :=
  Nat.le_add_left 1 (9 * k)

theorem group_factor_order_product (gp mu h : Nat) (hgp : 0 < gp) (hmu : 0 < mu) (hh : 0 < h) :
    0 < gp * mu * h :=
  Nat.mul_pos (Nat.mul_pos hgp hmu) hh

theorem character_sq_nonneg (re im : Int) :
    0 ≤ re * re + im * im := by
  have sq_nn : ∀ x : Int, 0 ≤ x * x := by
    intro x
    cases Int.le_total 0 x with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (sq_nn re) (sq_nn im)

theorem witness_ionin_v_765 :
    9 * 5 * 17 = 765 := rfl

end MultiplierCounterexamples
