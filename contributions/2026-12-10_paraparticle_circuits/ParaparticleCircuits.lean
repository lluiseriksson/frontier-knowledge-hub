namespace ParaparticleCircuits

theorem staggered_hopping_sign_flip (t : Int) :
    1 * t * (-1) = -t := by
  rw [Int.one_mul, Int.mul_neg, Int.mul_one]

theorem staggered_hopping_reverse_flip (t : Int) :
    (-1) * t * 1 = -t := by
  rw [Int.mul_one, Int.neg_mul, Int.one_mul]

theorem staggered_interaction_stays (c : Int) :
    (-1) * c * (-1) = -(-c) := by
  rw [Int.neg_mul, Int.one_mul, Int.mul_neg, Int.mul_one]

theorem particle_hole_spectral_trace_zero (c1 c2 : Int) :
    (c1 + c2) + (-c1 + -c2) = 0 := by
  rw [← Int.neg_add, Int.add_right_neg]

theorem chi_zero_trace_vanishes (e1 e2 : Int) (h1 : e1 = 0) (h2 : e2 = 0) :
    e1 + e2 = 0 := by
  rw [h1, h2, Int.add_zero]

theorem full_hamiltonian_sum_assoc (h1 h2 h3 : Int) :
    (h1 + h2) + h3 = h1 + (h2 + h3) :=
  Int.add_assoc h1 h2 h3

theorem projector_idempotent_scalar (p : Int) (hp : p = 0 ∨ p = 1) :
    p * p = p := by
  match hp with
  | Or.inl h => rw [h, Int.mul_zero]
  | Or.inr h => rw [h, Int.mul_one]

theorem flavor_projector_orthog : (1 : Int) * 0 = 0 := rfl

theorem two_flavor_coupling_exchange (vrb vbr : Int) :
    vrb + vbr = vbr + vrb :=
  Int.add_comm vrb vbr

theorem unitary_gauge_involution (s : Int) (hs : s = 1 ∨ s = -1) :
    s * s = 1 := by
  match hs with
  | Or.inl h => rw [h]; rfl
  | Or.inr h => rw [h]; rfl

theorem density_occupation_bounded (n : Int) (h0 : 0 <= n) (h1 : n <= 1) :
    0 <= n ∧ n <= 1 :=
  ⟨h0, h1⟩

theorem pairing_exchange_jperp_nonneg (j n : Int)
    (hj : 0 <= j) (hn : 0 <= n) :
    0 <= j * n :=
  Int.mul_nonneg hj hn

theorem perturbation_dH_additive (dEps dT dTau : Int) :
    dEps + (dT + dTau) = (dEps + dT) + dTau :=
  (Int.add_assoc dEps dT dTau).symm

theorem ideal_limit_vanishes_disorders (t chi h2 h3 d : Int) (hd : d = 0) :
    t + chi + h2 + h3 + d = t + chi + h2 + h3 := by
  rw [hd, Int.add_zero]

theorem circuit_josephson_energy_pos (ej : Int) (h : 0 < ej) :
    0 <= ej :=
  Int.le_of_lt h

theorem fock_mode_count_sum (nR nB : Int)
    (h1 : 0 <= nR) (h2 : 0 <= nB) :
    0 <= nR + nB :=
  Int.add_nonneg h1 h2

theorem hopping_hermiticity_pair (tRe : Int) :
    tRe + (-tRe) = 0 :=
  Int.add_right_neg tRe

theorem statistics_phase_square_one : (-1 : Int) * (-1) = 1 := rfl

theorem spectral_mirror_pair_avg (e : Int) :
    (e + (-e)) = 0 :=
  Int.add_right_neg e

theorem empty_fock_vacuum_energy : (0 : Int) * 0 = 0 := rfl

end ParaparticleCircuits
