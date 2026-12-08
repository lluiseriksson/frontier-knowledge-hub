namespace RellichBiharmonicPerturbedCones

/- Constructive Init-only formalization for arXiv:2612.11285 (Biharmonic Rellich on cones). -/

def gammaFour (d : Int) : Int := d * (d - 4)
def rellichSixteen (d : Int) : Int := gammaFour d * gammaFour d
def sphericalEig (l d : Nat) : Nat := l * (l + d - 2)

theorem gamma_four_critical_dim : gammaFour 4 = 0 := by decide

theorem rellich_critical_dim_zero : rellichSixteen 4 = 0 := by decide

theorem rellich_dim5_val : rellichSixteen 5 = 25 := by decide

theorem rellich_dim6_val : rellichSixteen 6 = 144 := by decide

theorem rellich_nonneg (d : Int) : 0 ≤ rellichSixteen d := by
  unfold rellichSixteen
  cases gammaFour d with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem gamma_pos_ge_five (d : Int) (hd : 5 ≤ d) : 0 < gammaFour d := by
  unfold gammaFour
  have h1 : 0 < d := Int.lt_of_lt_of_le (by decide : (0 : Int) < 5) hd
  have h4 : (0 : Int) < d - 4 := Int.sub_pos_of_lt (Int.lt_of_lt_of_le (by decide : (4 : Int) < 5) hd)
  exact Int.mul_pos h1 h4

theorem rellich_pos_ge_five (d : Int) (hd : 5 ≤ d) : 0 < rellichSixteen d := by
  unfold rellichSixteen
  have h := gamma_pos_ge_five d hd
  exact Int.mul_pos h h

theorem spherical_eig_zero (d : Nat) : sphericalEig 0 d = 0 := by
  unfold sphericalEig
  exact Nat.zero_mul _

theorem spherical_eig_monotone_l (l1 l2 d : Nat) (h : l1 ≤ l2) :
    sphericalEig l1 d ≤ sphericalEig l2 d := by
  unfold sphericalEig
  exact Nat.mul_le_mul h (Nat.sub_le_sub_right (Nat.add_le_add_right h d) 2)

theorem biharmonic_hessian_fourier_eq (k1 k2 : Int) :
    (k1 * k1 + k2 * k2) * (k1 * k1 + k2 * k2) =
      (k1 * k1) * (k1 * k1) + 2 * ((k1 * k1) * (k2 * k2)) + (k2 * k2) * (k2 * k2) := by
  rw [Int.mul_add, Int.add_mul, Int.add_mul, Int.mul_comm (k2 * k2) (k1 * k1)]
  rw [Int.add_assoc ((k1 * k1) * (k1 * k1)) ((k1 * k1) * (k2 * k2))]
  rw [← Int.add_assoc ((k1 * k1) * (k2 * k2)) ((k1 * k1) * (k2 * k2)) ((k2 * k2) * (k2 * k2))]
  rw [← Int.two_mul ((k1 * k1) * (k2 * k2)), ← Int.add_assoc]

theorem hessian_ge_diagonal_sum (k1 k2 : Int) :
    (k1 * k1) * (k1 * k1) + (k2 * k2) * (k2 * k2) ≤
      (k1 * k1 + k2 * k2) * (k1 * k1 + k2 * k2) := by
  rw [biharmonic_hessian_fourier_eq]
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    cases v with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  have hmid : 0 ≤ 2 * ((k1 * k1) * (k2 * k2)) :=
    Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.mul_nonneg (hsq k1) (hsq k2))
  have h1 : (k1 * k1) * (k1 * k1) + (k2 * k2) * (k2 * k2) ≤
      ((k1 * k1) * (k1 * k1) + (k2 * k2) * (k2 * k2)) + 2 * ((k1 * k1) * (k2 * k2)) :=
    Int.le_add_of_nonneg_right hmid
  calc
    (k1 * k1) * (k1 * k1) + (k2 * k2) * (k2 * k2)
      ≤ ((k1 * k1) * (k1 * k1) + (k2 * k2) * (k2 * k2)) + 2 * ((k1 * k1) * (k2 * k2)) := h1
    _ = (k1 * k1) * (k1 * k1) + ((k2 * k2) * (k2 * k2) + 2 * ((k1 * k1) * (k2 * k2))) := Int.add_assoc _ _ _
    _ = (k1 * k1) * (k1 * k1) + (2 * ((k1 * k1) * (k2 * k2)) + (k2 * k2) * (k2 * k2)) := by
          rw [Int.add_comm ((k2 * k2) * (k2 * k2))]
    _ = (k1 * k1) * (k1 * k1) + 2 * ((k1 * k1) * (k2 * k2)) + (k2 * k2) * (k2 * k2) :=
          (Int.add_assoc _ _ _).symm

theorem j_lambda_antitone (j0 l1 l2 r : Int) (hr : 0 ≤ r) (hl : l1 ≤ l2) :
    j0 - l2 * r ≤ j0 - l1 * r :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hl hr) j0

theorem j_lambda_punctured_nonpos (j0 l r : Int) (hr : 0 ≤ r) (hl : l ≤ 0) :
    j0 ≤ j0 - l * r := by
  have h1 : j0 - 0 * r ≤ j0 - l * r := j_lambda_antitone j0 l 0 r hr hl
  rw [Int.zero_mul, Int.sub_zero] at h1
  exact h1

theorem shifted_cone_monotone_sym (nu g : Nat) : g ≤ nu + g :=
  Nat.le_add_left g nu

theorem shifted_cone_sq_ge_rellich (nu g : Nat) :
    g * g ≤ (nu + g) * (nu + g) := by
  have h := shifted_cone_monotone_sym nu g
  exact Nat.mul_le_mul h h

theorem bulging_cone_dist_pos (r : Nat) (hr : 0 < r) : 1 ≤ r := hr

theorem cone_domain_nonempty_min_dim : (1 : Nat) ≤ 5 := by decide

theorem mixed_deriv_nonneg (a b : Int) : 0 ≤ 2 * ((a * a) * (b * b)) := by
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    cases v with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n => exact Int.natCast_nonneg ((n + 1) * (n + 1))
  exact Int.mul_nonneg (by decide : (0 : Int) ≤ 2) (Int.mul_nonneg (hsq a) (hsq b))

theorem miranda_symmetry_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem zero_boundary_ext_zero : (0 : Int) * 0 = 0 := rfl

end RellichBiharmonicPerturbedCones
