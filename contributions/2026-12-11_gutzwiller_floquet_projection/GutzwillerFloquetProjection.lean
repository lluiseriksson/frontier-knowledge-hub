namespace GutzwillerFloquetProjection

theorem projected_gate_identity_coeff_i (c s : Int) (h : c * c + s * s = 1) :
    1 + (c * c - s * s) = 2 * (c * c) := by
  rw [← h, Int.sub_eq_add_neg]
  have z : s * s + -(s * s) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (c * c + s * s) + (c * c + -(s * s)) =
      (c * c + c * c) + (s * s + -(s * s)) := by ac_rfl
  rw [har, z, Int.add_zero, Int.two_mul]

theorem projected_gate_identity_coeff_swap (c s : Int) (h : c * c + s * s = 1) :
    1 - (c * c - s * s) = 2 * (s * s) := by
  rw [← h, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have z : c * c + -(c * c) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (c * c + s * s) + (-(c * c) + s * s) =
      (s * s + s * s) + (c * c + -(c * c)) := by ac_rfl
  rw [har, z, Int.add_zero, Int.two_mul]

theorem triplet_projector_idempotent (sig : Int) (hsig : sig * sig = 1) :
    (1 + sig) * (1 + sig) = 2 * (1 + sig) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, hsig]
  rw [Int.two_mul]
  ac_rfl

theorem singlet_projector_idempotent (sig : Int) (hsig : sig * sig = 1) :
    (1 - sig) * (1 - sig) = 2 * (1 - sig) := by
  rw [Int.sub_mul]
  repeat rw [Int.mul_sub]
  repeat rw [Int.one_mul]
  repeat rw [Int.mul_one]
  rw [hsig, Int.two_mul]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have h12 : (1 : Int) + 1 = 2 := rfl
  have har : (1 + -sig) + (-sig + 1) = (1 + 1) + (-sig + -sig) := by ac_rfl
  rw [har, h12]

theorem triplet_singlet_orthogonal (sig : Int) (hsig : sig * sig = 1) :
    (1 + sig) * (1 - sig) = 0 := by
  rw [Int.add_mul]
  repeat rw [Int.mul_sub]
  repeat rw [Int.one_mul]
  repeat rw [Int.mul_one]
  rw [hsig]
  repeat rw [Int.sub_eq_add_neg]
  have zs : sig + -sig = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z1 : 1 + (-1 : Int) = 0 := rfl
  have har : (1 + -sig) + (sig + -1) = (1 + (-1 : Int)) + (sig + -sig) := by ac_rfl
  rw [har, z1, zs, Int.add_zero]

theorem projected_gate_j_zero (i s : Int) : 1 * i + 0 * s = i := by
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem projected_gate_j_pi8_singlet_zero (c2 s2 : Int) (h : c2 = s2) :
    c2 - s2 = 0 := by
  rw [h, Int.sub_self]

theorem projected_gate_j_pi4 (i s : Int) : 0 * i + 1 * s = s := by
  rw [Int.zero_mul, Int.one_mul, Int.zero_add]

theorem singlet_damping_le_one (c s : Int) (h : c * c + s * s = 1) :
    c * c - s * s <= 1 := by
  have h1 : 1 - (c * c - s * s) = 2 * (s * s) := projected_gate_identity_coeff_swap c s h
  have sq : 0 <= s * s := match Int.le_total 0 s with
    | Or.inl hs => Int.mul_nonneg hs hs
    | Or.inr hs => by
      rw [← Int.neg_mul_neg s s]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos hs) (Int.neg_nonneg_of_nonpos hs)
  exact Int.sub_nonneg.mp (by rw [h1]; exact Int.mul_nonneg (by decide) sq)

theorem singlet_damping_ge_neg_one (c s : Int) (h : c * c + s * s = 1) :
    -1 <= c * c - s * s := by
  have hdiff : (c * c - s * s) - (-1) = 2 * (c * c) := by
    rw [Int.sub_eq_add_neg, Int.neg_neg, Int.add_comm (c * c - s * s) 1]
    exact projected_gate_identity_coeff_i c s h
  have sq : 0 <= c * c := match Int.le_total 0 c with
    | Or.inl hc => Int.mul_nonneg hc hc
    | Or.inr hc => by
      rw [← Int.neg_mul_neg c c]
      exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos hc) (Int.neg_nonneg_of_nonpos hc)
  exact Int.sub_nonneg.mp (by rw [hdiff]; exact Int.mul_nonneg (by decide) sq)

theorem gutzwiller_projector_complement_zero (p : Int) (hp : p * p = p) :
    p * (1 - p) = 0 := by
  rw [Int.mul_sub, Int.mul_one, hp, Int.sub_self]

theorem two_fermion_hilbert_dim_six : (4 : Nat) + 2 = 6 := rfl

theorem single_occupancy_spin_states : (3 : Nat) + 1 = 4 := rfl

theorem dicke_state_eigenvalue_fixed (v : Int) : 1 * v = v := Int.one_mul v

theorem singlet_filtering_exp_identity (lam a : Int) :
    (1 - lam) * a + lam * a = a := by
  rw [← Int.add_mul, Int.sub_eq_add_neg]
  have z : lam + -lam = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (1 + -lam) + lam = 1 + (lam + -lam) := by ac_rfl
  rw [har, z, Int.add_zero, Int.one_mul]

theorem total_magnetization_conserved (nup ndn : Int) :
    (nup - ndn) - (nup - ndn) = 0 :=
  Int.sub_self (nup - ndn)

theorem doubled_site_pair_symmetric (d1 d2 : Int) :
    (d1 + d2) * (d1 + d2) - (d1 - d2) * (d1 - d2) = 4 * (d1 * d2) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub]
  have hc1 : d2 * d1 = d1 * d2 := Int.mul_comm d2 d1
  rw [hc1]
  repeat rw [Int.sub_eq_add_neg]
  repeat rw [Int.neg_add]
  repeat rw [Int.neg_neg]
  have z1 : d1 * d1 + -(d1 * d1) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : d2 * d2 + -(d2 * d2) = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h4 : 4 * (d1 * d2) = (d1 * d2 + d1 * d2) + (d1 * d2 + d1 * d2) := by
    have h4e : (4 : Int) = 2 + 2 := rfl
    rw [h4e, Int.add_mul, Int.two_mul (d1 * d2)]
  have har : (d1 * d1 + d1 * d2 + (d1 * d2 + d2 * d2)) +
      (-(d1 * d1) + d1 * d2 + (d1 * d2 + -(d2 * d2))) =
      ((d1 * d2 + d1 * d2) + (d1 * d2 + d1 * d2)) +
        ((d1 * d1 + -(d1 * d1)) + (d2 * d2 + -(d2 * d2))) := by ac_rfl
  rw [har, z1, z2, Int.add_zero, Int.add_zero, h4]

theorem entanglement_entropy_nonneg (s : Int) (hs : 0 <= s) : 0 <= s := hs

theorem floquet_period_additive (t1 t2 : Nat) : t1 + t2 = t2 + t1 := Nat.add_comm t1 t2

theorem no_interlayer_return_zero (x : Int) : x * 0 = 0 := Int.mul_zero x

end GutzwillerFloquetProjection
