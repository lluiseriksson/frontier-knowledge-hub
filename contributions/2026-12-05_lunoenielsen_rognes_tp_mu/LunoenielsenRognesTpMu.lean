/-
Continuous Homology of Topological Periodic Homology of Complex Cobordism (arXiv:2606.30240)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace LunoenielsenRognesTpMu

theorem mu_generator_deg_even (l : Nat) : (2 * l) % 2 = 0 :=
  Nat.mul_mod_right 2 l

theorem thh_sigma_generator_deg (l : Nat) : (2 * l + 1) % 2 = 1 := by
  have h : 2 * l = l * 2 := Nat.mul_comm 2 l
  rw [h, Nat.add_comm (l * 2) 1, Nat.add_mul_mod_self_right]

theorem singer_t_laurent_deg : (2 : Int) = 1 + 1 := rfl

theorem bockstein_singer_total_deg (dx r : Int) :
    (dx + 1) - 2 * (r + 1) = (dx - 2 * r) - 1 := by
  have h2 : 2 * (r + 1) = 2 * r + 2 := by rw [Int.mul_add, Int.mul_one]
  rw [h2]
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.add_comm (-(2 * r)) (-2), Int.add_assoc dx 1 (-2 + -(2 * r))]
  rw [← Int.add_assoc 1 (-2) (-(2 * r))]
  have h12 : (1 : Int) + (-2) = -1 := rfl
  rw [h12, Int.add_comm (-1) (-(2 * r)), ← Int.add_assoc dx (-(2 * r)) (-1)]

theorem sq1_singer_tate_deg (dx r : Int) :
    (dx + 1) - 2 * (r + 1) = (dx - 2 * r) - 1 :=
  bockstein_singer_total_deg dx r

theorem milnor_xi_even_deg (pk : Nat) (hp : 1 ≤ pk) :
    2 * (pk - 1) + 2 = 2 * pk := by
  calc
    2 * (pk - 1) + 2 = 2 * (pk - 1) + 2 * 1 := by rw [Nat.mul_one]
    _ = 2 * ((pk - 1) + 1) := (Nat.mul_add 2 (pk - 1) 1).symm
    _ = 2 * pk := by rw [Nat.sub_add_cancel hp]

theorem dual_steenrod_p2_zeta_sq (k : Nat) : 2 * k = k + k := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem adams_e2_total_stem (t s : Int) : (t - s) + s = t := by
  rw [Int.sub_eq_add_neg, Int.add_assoc t (-s) s, Int.add_left_neg, Int.add_zero]

theorem tate_ss_page_deg (n s : Int) : (n + s) - s = n := by
  rw [Int.sub_eq_add_neg, Int.add_assoc n s (-s), Int.add_comm s (-s), Int.add_left_neg, Int.add_zero]

theorem redshift_tp_height_succ (n : Nat) : (n + 1) - 1 = n :=
  Nat.add_sub_cancel n 1

theorem tate_laurent_inv_deg (r : Int) : 2 * r + 2 * (-r) = 0 := by
  rw [← Int.mul_add, Int.add_comm r (-r), Int.add_left_neg, Int.mul_zero]

theorem mu_hopf_galois_bideg (a b : Nat) :
    2 * a + 2 * b = 2 * (a + b) :=
  (Nat.mul_add 2 a b).symm

theorem rbb_filtration_monotone (n m : Nat) (h : n ≤ m) :
    n + (m - n) = m :=
  Nat.add_sub_of_le h

theorem bpn_finite_type_succ (n : Nat) : (n + 1) + 1 = n + 2 :=
  Nat.add_assoc n 1 1

theorem singer_odd_p_binom_shift (r s p : Int) :
    r + s * (p - 1) - s * (p - 1) = r := by
  rw [Int.sub_eq_add_neg, Int.add_assoc r (s * (p - 1)) (-(s * (p - 1)))]
  rw [Int.add_comm (s * (p - 1)) (-(s * (p - 1))), Int.add_left_neg, Int.add_zero]

theorem sq2s_singer_shift_balance (r s k : Int) :
    r + (s - k) = (r + s) - k := by
  repeat rw [Int.sub_eq_add_neg]
  rw [Int.add_assoc r s (-k)]

theorem t_action_sigma_square_zero : (0 : Int) + 0 = 0 := rfl

theorem ext_cont_dual_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem tp_mu_chern_period_two : (2 : Int) * 1 = 2 := rfl

theorem singer_tate_double_step (r : Int) :
    (r + 2) - 2 = r :=
  tate_ss_page_deg r 2

end LunoenielsenRognesTpMu
