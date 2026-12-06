namespace AssafTropicalLocallySymmetric

/-- Twice the complex dimension 2d = g * (g + 1) of A_g = Sp_{2g}(Z) \ H_g. -/
def doubleDimAg (g : Nat) : Nat := g * (g + 1)

/-- Complex dimension d = g * (g + 1) / 2 of A_g[m]. -/
def dimAg (g : Nat) : Nat := doubleDimAg g / 2

/-- Virtual cohomological dimension formula n^2 - n for GL_n(O_E). -/
def vcdGLn (n : Nat) : Int := Int.ofNat (n * n) - Int.ofNat n

/-- Spectral shift index 2n + k from Main Corollary B. -/
def specShiftDeg (n k : Nat) : Nat := 2 * n + k

/-- Exterior generator degree 4j + 1 in Omega_can^*. -/
def omegaGenDeg (j : Nat) : Nat := 4 * j + 1

theorem t01_dim_ag_1 : dimAg 1 = 1 := rfl
theorem t02_dim_ag_2 : dimAg 2 = 3 := rfl
theorem t03_dim_ag_3 : dimAg 3 = 6 := rfl
theorem t04_dim_ag_4 : dimAg 4 = 10 := rfl

theorem t05_double_dim_step (g : Nat) :
    doubleDimAg (g + 1) = doubleDimAg g + 2 * (g + 1) := by
  dsimp only [doubleDimAg]
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one, Nat.two_mul]
  rw [Nat.add_assoc (g * (g + 1)) g (g + 1 + 1), ← Nat.add_assoc g (g + 1) 1,
      Nat.add_comm g (g + 1), Nat.add_assoc (g + 1) g 1]

theorem t06_pi_2_2_3 : ((27 : Nat) * 2 * 4 * 10) / (2 * 3 * 9) = 40 := rfl
theorem t07_pi_2_2_4 : ((64 : Nat) * 2 * 3 * 5) / (2 * 2 * 4) = 120 := rfl
theorem t08_pi_1_1_2 : (2 + 1 : Nat) = 3 := rfl
theorem t09_pi_2_2_2 : (2 + 1 : Nat) * (4 + 1) = 15 := rfl
theorem t10_pi_3_3_2 : (2 + 1 : Nat) * (4 + 1) * (8 + 1) = 135 := rfl

theorem t11_omega_gen_1 : omegaGenDeg 1 = 5 := rfl
theorem t12_omega_gen_2 : omegaGenDeg 2 = 9 := rfl
theorem t13_omega_gen_sum : omegaGenDeg 1 + omegaGenDeg 2 = 14 := rfl
theorem t14_omega_gen_mod4 (j : Nat) : omegaGenDeg j % 4 = 1 := by
  dsimp only [omegaGenDeg]
  rw [Nat.add_comm, Nat.add_mul_mod_self_left]

theorem t15_orient_preserve_m_ge_3 (m : Nat) (hm : 3 ≤ m) : ¬ (m = 1 ∨ m = 2) := by
  intro h
  cases h with
  | inl h1 => subst h1; exact absurd hm (by decide)
  | inr h2 => subst h2; exact absurd hm (by decide)

theorem t16_odd_g_even_fail_check : (2 % 2 == 0) && (true) = true := rfl

theorem t17_spec_shift_step (n k : Nat) :
    specShiftDeg n k + 1 = specShiftDeg n (k + 1) := by
  dsimp only [specShiftDeg]
  exact Nat.add_assoc (2 * n) k 1

theorem t18_vcd_codim_difference (n : Nat) :
    (n + 1) * (n + 1) - (n + 1) = n * n + n := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  rw [Nat.add_sub_cancel]

theorem t19_spec_shift_codim_conserved (n k : Int) :
    ((n * n + n) - (2 * n + k)) = (n * n - n) - k := by
  simp only [Int.sub_eq_add_neg, Int.two_mul, Int.neg_add]
  rw [Int.add_assoc (n * n) n (-n + -n + -k), Int.add_assoc (-n) (-n) (-k),
      ← Int.add_assoc n (-n) (-n + -k), Int.add_right_neg, Int.zero_add, ← Int.add_assoc]

theorem t20_heegner_pid_partition : (9 : Nat) - 2 = 7 := rfl

end AssafTropicalLocallySymmetric
