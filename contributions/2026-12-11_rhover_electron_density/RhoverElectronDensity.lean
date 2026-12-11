namespace RhoverElectronDensity

theorem loss_scaled_by_ten (lrho lgrad : Int) :
    10 * lrho + 1 * lgrad = 10 * lrho + lgrad := by
  rw [Int.one_mul]

theorem loss_nonneg (lrho lgrad : Int) (h1 : 0 <= lrho) (h2 : 0 <= lgrad) :
    0 <= 10 * lrho + lgrad :=
  Int.add_nonneg (Int.mul_nonneg (by decide) h1) h2

theorem hirshfeld_charge_conservation_two (z1 z2 n1 n2 : Int) :
    (z1 - n1) + (z2 - n2) = (z1 + z2) - (n1 + n2) := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add]
  ac_rfl

theorem hirshfeld_weights_partition (p1 p2 p3 : Int) (h : p1 + p2 + p3 = 1) :
    1 - (p1 + p2) = p3 := by
  rw [← h, Int.sub_eq_add_neg]
  have z : (p1 + p2) + -(p1 + p2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (p1 + p2 + p3) + -(p1 + p2) = p3 + ((p1 + p2) + -(p1 + p2)) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem nmae_scale_invariance_cross (c num den : Int) :
    (c * num) * den = num * (c * den) := by
  ac_rfl

theorem nmae_triangle_step (v d_ref d_approx : Int) :
    v - d_approx = (v - d_ref) + (d_ref - d_approx) := by
  repeat rw [Int.sub_eq_add_neg]
  have z : -d_ref + d_ref = 0 := by
    rw [Int.add_comm (-d_ref), ← Int.sub_eq_add_neg, Int.sub_self]
  have har : (v + -d_ref) + (d_ref + -d_approx) = (v + -d_approx) + (-d_ref + d_ref) := by ac_rfl
  rw [har, z, Int.add_zero]

theorem lpp_ratio_strict_lt_one (s : Int) : s < s + 1 := by
  have hsub : (s + 1) - s = 1 := by
    rw [Int.sub_eq_add_neg]
    have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
    have har : (s + 1) + -s = 1 + (s + -s) := by ac_rfl
    rw [har, z, Int.add_zero]
  exact Int.sub_pos.mp (by rw [hsub]; decide)

theorem lpp_ratio_nonneg_num_pos_den (s : Int) (hs : 0 <= s) :
    0 <= s ∧ 0 < s + 1 :=
  And.intro hs (Int.lt_of_lt_of_le (by decide) (Int.le_add_of_nonneg_left hs))

theorem virial_twice_kinetic (t neg_xf : Int) (h : 2 * t = neg_xf) :
    t + t = neg_xf := by
  rw [← Int.two_mul t]
  exact h

theorem energy_decomp_associative (ts ees exc elpp : Int) :
    ((ts + ees) + exc) + elpp = (ts + ees) + (exc + elpp) :=
  Int.add_assoc (ts + ees) exc elpp

theorem chemical_accuracy_above_98 : (99 : Nat) > 98 := Nat.le_refl 99

theorem density_fit_normal_eq_symmetric (a b x : Int) :
    a * (x * b) = (a * b) * x := by
  ac_rfl

theorem squared_fit_error_nonneg (r d : Int) : 0 <= (r - d) * (r - d) :=
  match Int.le_total 0 (r - d) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (r - d) (r - d)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem weighted_fit_error_nonneg (w r d : Int) (hw : 0 <= w) :
    0 <= w * ((r - d) * (r - d)) :=
  Int.mul_nonneg hw (squared_fit_error_nonneg r d)

theorem coulomb_integral_bilinearity (c1 c2 j1 j2 : Int) :
    (c1 + c2) * (j1 + j2) = c1 * j1 + c1 * j2 + (c2 * j1 + c2 * j2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add]

theorem zero_density_error_zero_nmae (r : Int) : r - r = 0 := Int.sub_self r

theorem neutral_molecule_charge_zero (z n : Int) (h : z = n) : z - n = 0 := by
  rw [h, Int.sub_self]

theorem atomic_shell_electron_sum (s p d_el : Nat) :
    s + p + d_el = s + (p + d_el) := Nat.add_assoc s p d_el

theorem fock_matrix_additive (hcore jmat vxc : Int) :
    (hcore + jmat) + vxc = hcore + (jmat + vxc) :=
  Int.add_assoc hcore jmat vxc

theorem linear_scaling_subgrid_partition (n1 n2 n3 : Nat) :
    n1 + n2 + n3 = (n1 + n3) + n2 := by
  rw [Nat.add_assoc, Nat.add_comm n2 n3, ← Nat.add_assoc]

end RhoverElectronDensity
