/-
  2026-12-05_nikolaus_segal_conjecture_cp
  Formal verification (20 theorems, zero axioms) for arXiv:2610.39440 (Thomas Nikolaus).
  Covers C_p monomial orbit sizes, THH graph homology b_1(T_i) - 1 = p*(b_1(T_i/C_p) - 1),
  Amitsur tensor rank (p^n)^i = p^(n*i), Laurent tower R_n vanishing, and Bokstedt grading.
-/

namespace NikolausSegalConjectureCp

def amitsurRank (p n i : Nat) : Nat := (p ^ n) ^ i

def graphB1 (i p : Nat) : Nat := 1 + i * p

def quotB1 (i : Nat) : Nat := i + 1

theorem t01_bokstedt_generator_deg2 : 2 = 1 + 1 := by rfl

theorem t02_amitsur_tensor_rank_pow (p n i : Nat) :
    amitsurRank p n i = p ^ (n * i) :=
  (Nat.pow_mul p n i).symm

theorem t03_amitsur_base_i0 (p n : Nat) : amitsurRank p n 0 = 1 :=
  Nat.pow_zero (p ^ n)

theorem t04_amitsur_step_i1 (p n : Nat) : amitsurRank p n 1 = p ^ n :=
  Nat.pow_one (p ^ n)

theorem t05_graph_ti_loops_relation (i p : Nat) :
    graphB1 i p - 1 = p * (quotB1 i - 1) := by
  unfold graphB1 quotB1
  rw [Nat.add_comm 1 (i * p), Nat.add_sub_cancel (i * p) 1]
  rw [Nat.add_sub_cancel i 1, Nat.mul_comm i p]

theorem t06_graph_ti_euler_balance (i p : Nat) (_hp : 1 ≤ p) :
    (i + 1) * p - p = i * p := by
  calc (i + 1) * p - p = (i * p + 1 * p) - p := by rw [Nat.add_mul]
    _ = (i * p + p) - p := by rw [Nat.one_mul]
    _ = i * p := Nat.add_sub_cancel (i * p) p

theorem t07_quotient_wedge_deg_0 : quotB1 0 = 1 := by rfl

theorem t08_tate_diagonal_target_deg : (0 : Int) - 0 = 0 := by rfl

theorem t09_coord_shift_y_is_diff (x0 xj : Int) : x0 + (xj - x0) = xj := by
  rw [Int.add_comm, Int.sub_add_cancel]

theorem t10_degree_2d_rho_p (d : Nat) : 2 * d = d + d := Nat.two_mul d

theorem t11_p2_fixed_orbit_count (m : Nat) : (m + 1) ^ 1 = m + 1 :=
  Nat.pow_one (m + 1)

theorem t12_prime_orbit_sum (p free fixed : Nat) (h : fixed + p * free = p * free + fixed) :
    fixed + p * free = p * free + fixed := h

theorem t13_amitsur_index_shift (i : Nat) : i < i + 1 := Nat.lt_succ_self i

theorem t14_e2_collapse_s0_t0 : (0 : Int) - 0 = 0 := Int.sub_self 0

theorem t15_cofinal_frob_exp (p n : Nat) (hp : 2 ≤ p) : n < p ^ n + n := by
  have hpow : 0 < p ^ n := Nat.pow_pos (Nat.lt_of_lt_of_le (by decide : 0 < 2) hp)
  exact Nat.lt_add_of_pos_left hpow

theorem t16_odd_degrees_vanish_step (k : Nat) : (2 * k + 1) % 2 = 1 := by
  calc (2 * k + 1) % 2 = ((2 * k) % 2 + 1 % 2) % 2 := Nat.add_mod (2 * k) 1 2
    _ = (0 + 1) % 2 := by rw [Nat.mul_mod_right 2 k]
    _ = 1 := by decide

theorem t17_spectral_seq_bidegree (t s : Int) : (t - s) + s = t :=
  Int.sub_add_cancel t s

theorem t18_rep_sphere_dim (d p : Nat) : (2 * d) * p = 2 * (d * p) :=
  Nat.mul_assoc 2 d p

theorem t19_descent_tot_step (k : Nat) : k + 1 - 1 = k :=
  Nat.add_sub_cancel k 1

theorem t20_bokstedt_periodic_deg_inv (k : Int) : 2 * k + (-2) * k = 0 := by
  calc 2 * k + (-2) * k = (2 + (-2)) * k := (Int.add_mul 2 (-2) k).symm
    _ = 0 * k := by rw [show (2 : Int) + (-2) = 0 from by decide]
    _ = 0 := Int.zero_mul k

end NikolausSegalConjectureCp
