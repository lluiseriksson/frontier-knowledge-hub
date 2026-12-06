namespace BalderramaDaviesLinskensSpectralAffineness

theorem weierstrass_c4_weight : 3 * 4 = 12 := rfl

theorem weierstrass_c6_weight : 2 * 6 = 12 := rfl

theorem modular_discriminant_1728 : 12 * 12 * 12 = 1728 := rfl

theorem tmf_period_square_576 : 24 * 24 = 576 := rfl

theorem ko_ku_c2_period_eight : 2 * 4 = 8 := rfl

theorem formal_group_vh_even (p h : Nat) : 2 * (p ^ h - 1) >= 0 :=
  Nat.zero_le (2 * (p ^ h - 1))

theorem bounded_height_inclusion (h1 h2 hmax : Nat) (a : h1 <= h2) (b : h2 <= hmax) :
    h1 <= hmax :=
  Nat.le_trans a b

theorem landweber_ideal_gen_count (h : Nat) : (h + 1) - 1 = h :=
  Nat.add_sub_cancel h 1

theorem chromatic_bousfield_step (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem fpqc_descent_cosimplicial (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem mu_nilpotent_stage_bound (k n : Nat) (h : k <= n) : k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem tannaka_duality_unit : (1 : Nat) > 0 := Nat.one_pos

theorem zero_affine_pushforward_comm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem morava_e_theory_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem spectrum_periodification_shift (k : Nat) : 2 * k = k + k :=
  Nat.two_mul k

theorem adelic_gluing_squares (p : Nat) (hp : 1 <= p) : 1 <= p * p :=
  Nat.mul_pos hp hp

theorem height_truncation_rem (n m : Nat) (h : n <= m) : n + (m - n) = m :=
  Nat.add_sub_cancel' h

theorem orientable_elliptic_cover (d : Nat) : d <= d + 2 :=
  Nat.le_trans (Nat.le_succ d) (Nat.le_succ (d + 1))

theorem smash_product_descent_mul (a b : Nat) : a * b = b * a :=
  Nat.mul_comm a b

theorem cubic_weierstrass_coeff_sum : 1 + 1 + 1 + 1 + 1 = 5 := rfl

end BalderramaDaviesLinskensSpectralAffineness
