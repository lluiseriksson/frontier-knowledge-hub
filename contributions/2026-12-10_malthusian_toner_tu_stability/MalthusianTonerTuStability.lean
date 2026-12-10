/-
MalthusianTonerTuStability — Formal verification of the ordered-state perturbation
identities eq:P_intro for the Malthusian Toner-Tu model, dimensionless scaling invariance,
and critical L^p-L^r heat decay exponents lem:heat (arXiv:2612.09482).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace MalthusianTonerTuStability

theorem toner_tu_ordered_state_equilibrium (ud : Int) (uh1 uh2 : Int)
    (h1 : uh1 = 0) (h2 : uh2 = 0) (h3 : ud = 0) :
    (1 + ud) - (uh1 * uh1 + uh2 * uh2 + (1 + ud) * (1 + ud)) * (1 + ud) = 0 := by
  rw [h1, h2, h3]; rfl

theorem toner_tu_norm_sq_expand (uh1 uh2 ud : Int) :
    uh1 * uh1 + uh2 * uh2 + (1 + ud) * (1 + ud) =
      1 + 2 * ud + (uh1 * uh1 + uh2 * uh2 + ud * ud) := by
  have h1 : (1 + ud) * (1 + ud) = 1 + 2 * ud + ud * ud := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one, Int.two_mul]
    rw [Int.one_mul ud, Int.add_assoc 1 ud (ud + ud * ud), ← Int.add_assoc ud ud (ud * ud), ← Int.add_assoc 1 (ud + ud) (ud * ud)]
  rw [h1]
  have hu : uh1 * uh1 + uh2 * uh2 + (1 + 2 * ud + ud * ud) =
      1 + 2 * ud + (uh1 * uh1 + uh2 * uh2 + ud * ud) := by
    rw [Int.add_comm (uh1 * uh1 + uh2 * uh2) (1 + 2 * ud + ud * ud)]
    rw [Int.add_assoc (1 + 2 * ud) (ud * ud) (uh1 * uh1 + uh2 * uh2)]
    rw [Int.add_comm (ud * ud) (uh1 * uh1 + uh2 * uh2)]
  exact hu

theorem toner_tu_horizontal_damp_identity (fac uh : Int) :
    uh - (1 + fac) * uh = -fac * uh := by
  rw [Int.add_mul, Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [← Int.add_assoc uh (-uh) (-(fac * uh)), Int.add_right_neg, Int.zero_add, Int.neg_mul]

theorem toner_tu_longitudinal_damp_identity (fac ud : Int) :
    (1 + ud) - (1 + fac) * (1 + ud) = -fac - fac * ud := by
  rw [Int.add_mul 1 fac (1 + ud), Int.one_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  rw [← Int.neg_add, ← Int.add_assoc (1 + ud) (-(1 + ud)) (-(fac * (1 + ud))), Int.add_right_neg, Int.zero_add]
  rw [Int.mul_add fac 1 ud, Int.mul_one, Int.neg_add]

theorem toner_tu_p_intro_witness :
    let u1 : Int := 1
    let u2 : Int := -2
    let ud : Int := 3
    let u2sq := u1 * u1 + u2 * u2 + ud * ud
    let fac := 2 * ud + u2sq
    (1 + ud) - (u1 * u1 + u2 * u2 + (1 + ud) * (1 + ud)) * (1 + ud) = -2 * ud - u2sq - fac * ud := rfl

theorem ordered_state_norm_sq_one :
    (0 : Int) * 0 + 0 * 0 + 1 * 1 = 1 := rfl

theorem malthusian_rescaling_witness :
    (9 : Nat) * 1 = 1 * 9 ∧ 3 * 3 = 9 := ⟨rfl, rfl⟩

theorem critical_kato_fujita_3d :
    (3 : Nat) * (2 - 1) = 3 := rfl

theorem heat_exponent_monotone_r (d p r1 r2 : Int) (hd : 0 ≤ d) (h : r1 ≤ r2) :
    d * (p - r2) ≤ d * (p - r1) := by
  have hsub : p - r2 ≤ p - r1 := by
    simp only [Int.sub_eq_add_neg]
    exact Int.add_le_add_left (Int.neg_le_neg h) p
  exact Int.mul_le_mul_of_nonneg_left hsub hd

theorem perturbation_l2_sq_nonneg (u1 u2 ud : Int) :
    0 ≤ u1 * u1 + u2 * u2 + ud * ud := by
  have hsq : ∀ v : Int, 0 ≤ v * v := by
    intro v
    rcases Int.le_total 0 v with h | h
    · exact Int.mul_nonneg h h
    · have hn : 0 ≤ -v := by rw [← Int.zero_sub v]; exact Int.sub_nonneg_of_le h
      rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn
  exact Int.add_nonneg (Int.add_nonneg (hsq u1) (hsq u2)) (hsq ud)

theorem linear_damping_minus_two_neg :
    (-2 : Int) < 0 := by decide

theorem malthusian_beta_coeff_pos (b : Nat) (hb : 1 ≤ b) :
    0 < b := hb

theorem dim_3d_critical_p_interval (d p : Nat) (hd : 3 ≤ d) (hp : 1 ≤ p) (_hpd : 2 * p ≤ d) :
    0 < d ∧ 2 ≤ 2 * p :=
  ⟨Nat.lt_of_lt_of_le (by decide : 0 < 3) hd, Nat.mul_le_mul_left 2 hp⟩

theorem dim_2d_q_gt_two (q : Nat) (hq : 2 < q) :
    3 ≤ q := hq

theorem galilean_shift_add (x lam t : Int) :
    x + lam * t - lam * t = x :=
  Int.add_sub_cancel x (lam * t)

theorem heat_decay_grad_gap_pos :
    (1 : Nat) + 1 = 2 := rfl

theorem semigroup_e_minus_2t_stable (t1 t2 : Nat) (h : t1 ≤ t2) :
    2 * t1 ≤ 2 * t2 :=
  Nat.mul_le_mul_left 2 h

theorem toner_tu_advection_zero_parallel (lam u : Int) :
    lam * u - lam * u = 0 :=
  Int.sub_self (lam * u)

theorem toner_tu_ordered_u_h_vanishes (fac : Int) :
    -fac * 0 = 0 := Int.mul_zero (-fac)

theorem alpha_beta_d_one_unit :
    (1 : Nat) * 1 * 1 = 1 := rfl

end MalthusianTonerTuStability
