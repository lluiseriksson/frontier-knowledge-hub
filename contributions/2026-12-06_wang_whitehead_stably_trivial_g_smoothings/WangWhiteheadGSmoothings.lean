namespace WangWhiteheadGSmoothings

/-- Bass / Wall Whitehead rank rank(Wh_1(C_n)) = n/2 + 1 - d(n). -/
def wallRank (n divCount : Nat) : Nat := n / 2 + 1 - divCount

/-- Milnor torsion involution sign (-1)^{dim M + 1}. -/
def milnorSign : Nat → Int
  | n => if n % 2 == 0 then -1 else 1

theorem t01_wh1_c1_rank : wallRank 1 1 = 0 := rfl
theorem t02_wh1_c3_rank : wallRank 3 2 = 0 := rfl
theorem t03_wh1_c5_rank : wallRank 5 2 = 1 := rfl
theorem t04_wh1_c7_rank : wallRank 7 2 = 2 := rfl
theorem t05_wh1_c9_rank : wallRank 9 3 = 2 := rfl
theorem t06_wh1_c11_rank : wallRank 11 2 = 4 := rfl

theorem t07_ord_7_mod_3 : (7 : Nat) % 3 = 1 := rfl
theorem t08_ord_3_mod_11 : (3 ^ 5 : Nat) % 11 = 1 := rfl
theorem t09_ord_5_mod_11 : (5 ^ 5 : Nat) % 11 = 1 := rfl
theorem t10_ord_3_mod_13 : (3 ^ 3 : Nat) % 13 = 1 := rfl

theorem t11_milnor_odd_m_sign_5 : milnorSign 5 = 1 := rfl
theorem t12_milnor_odd_m_sign_7 : milnorSign 7 = 1 := rfl
theorem t13_milnor_even_m_sign_6 : milnorSign 6 = -1 := rfl
theorem t14_milnor_even_m_sign_8 : milnorSign 8 = -1 := rfl

theorem t15_milnor_sign_sq (n : Nat) : milnorSign n * milnorSign n = 1 := by
  dsimp only [milnorSign]
  cases h : (n % 2 == 0) <;> rfl

/-- Involution tau_1 conjugation fixed set symmetry x = (-1)^{n+1} x forces 2x = 0 when n even. -/
theorem t16_even_skew_double (x : Int) (h : x = -x) : x + x = 0 := by
  have h1 : x + x = x + -x := by conv => lhs; rhs; rw [h]
  rw [h1, Int.add_right_neg]

/-- Double Whitehead stabilization commutes trivially: (X (+) rho1) (+) rho2 = X (+) (rho1 + rho2). -/
theorem t17_rep_stab_assoc (d r1 r2 : Nat) : (d + r1) + r2 = d + (r1 + r2) := Nat.add_assoc d r1 r2

theorem t18_codim_ge_2_pos (c : Nat) (hc : 2 ≤ c) : 0 < c := Nat.lt_of_lt_of_le (by decide) hc

theorem t19_cyclic_order_ge_5 (n : Nat) (hn : 5 ≤ n) : 2 < n := Nat.lt_of_lt_of_le (by decide) hn

theorem t20_torsion_add_inv (a b : Int) : (a + b) - a = b := by
  rw [Int.add_comm a b, Int.add_sub_cancel]

end WangWhiteheadGSmoothings
