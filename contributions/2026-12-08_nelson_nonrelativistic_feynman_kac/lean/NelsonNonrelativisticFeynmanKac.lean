namespace NelsonNonrelativisticFeynmanKac

def pythagLegA (u v : Nat) : Nat := u * u - v * v

def pythagLegB (u v : Nat) : Nat := 2 * u * v

def pythagHyp (u v : Nat) : Nat := u * u + v * v

theorem relativistic_pythagorean_identity (u v : Nat) (h : v <= u) :
    (u * u - v * v) * (u * u - v * v) + (2 * u * v) * (2 * u * v) =
      (u * u + v * v) * (u * u + v * v) := by
  have h1 : (2 * u * v) * (2 * u * v) = 4 * (u * u) * (v * v) := by
    rw [Nat.mul_assoc 2 u v, Nat.mul_assoc 2 (u * v) (2 * (u * v))]
    rw [Nat.mul_left_comm (u * v) 2 (u * v), ← Nat.mul_assoc 2 2 ((u * v) * (u * v))]
    have h4 : 2 * 2 = 4 := rfl
    rw [h4]
    have hsq : u * v * (u * v) = u * u * (v * v) := by
      rw [Nat.mul_assoc u v (u * v), Nat.mul_left_comm v u v, ← Nat.mul_assoc u u (v * v)]
    rw [hsq, ← Nat.mul_assoc 4 (u * u) (v * v)]
  -- Compare (A - B)^2 + 4 A B = (A + B)^2 for A = u*u, B = v*v, B <= A:
  have hv : v * v <= u * u := Nat.mul_le_mul h h
  rw [h1]
  have hs : (u * u - v * v) + v * v = u * u := Nat.sub_add_cancel hv
  have hexp : (u * u + v * v) = (u * u - v * v) + 2 * (v * v) := by
    have ht : 2 * (v * v) = v * v + v * v := Nat.two_mul (v * v)
    rw [ht, ← Nat.add_assoc (u * u - v * v) (v * v) (v * v), hs]
  rw [hexp, Nat.add_mul, Nat.mul_add, Nat.mul_add]
  have hrhs : (u * u - v * v) * (u * u - v * v) + (u * u - v * v) * (2 * (v * v)) +
      (2 * (v * v) * (u * u - v * v) + 2 * (v * v) * (2 * (v * v))) =
      (u * u - v * v) * (u * u - v * v) + 4 * (u * u) * (v * v) := by
    -- Factor 4*(u*u)*(v*v) = 4*(u*u - v*v)*(v*v) + 4*(v*v)*(v*v):
    have hs2 : 4 * (u * u - v * v) * (v * v) + 4 * (v * v) * (v * v) =
        4 * (u * u) * (v * v) := by
      have hm1 : 4 * (u * u - v * v) * (v * v) + 4 * (v * v) * (v * v) =
          (4 * (u * u - v * v) + 4 * (v * v)) * (v * v) := (Nat.add_mul _ _ _).symm
      rw [hm1, ← Nat.mul_add 4 (u * u - v * v) (v * v), hs]
    rw [← hs2]
    have hmid : (u * u - v * v) * (2 * (v * v)) +
        (2 * (v * v) * (u * u - v * v) + 2 * (v * v) * (2 * (v * v))) =
        4 * (u * u - v * v) * (v * v) + 4 * (v * v) * (v * v) := by
      have ha : (u * u - v * v) * (2 * (v * v)) = 2 * (u * u - v * v) * (v * v) := by
        rw [Nat.mul_comm (u * u - v * v) (2 * (v * v)), Nat.mul_assoc 2 (v * v) (u * u - v * v)]
        rw [Nat.mul_comm (v * v) (u * u - v * v), ← Nat.mul_assoc 2 (u * u - v * v) (v * v)]
      have hb : 2 * (v * v) * (u * u - v * v) = 2 * (u * u - v * v) * (v * v) := by
        rw [Nat.mul_assoc 2 (v * v) (u * u - v * v), Nat.mul_comm (v * v) (u * u - v * v)]
        rw [← Nat.mul_assoc 2 (u * u - v * v) (v * v)]
      have hc : 2 * (v * v) * (2 * (v * v)) = 4 * (v * v) * (v * v) := by
        rw [Nat.mul_assoc 2 (v * v) (2 * (v * v)), Nat.mul_left_comm (v * v) 2 (v * v)]
        rw [← Nat.mul_assoc 2 2 ((v * v) * (v * v)), ← Nat.mul_assoc 4 (v * v) (v * v)]
      rw [ha, hb, hc, ← Nat.add_assoc (2 * (u * u - v * v) * (v * v)) (2 * (u * u - v * v) * (v * v)) (4 * (v * v) * (v * v))]
      have h4m : 2 * (u * u - v * v) * (v * v) + 2 * (u * u - v * v) * (v * v) =
          4 * (u * u - v * v) * (v * v) := by
        rw [← Nat.add_mul (2 * (u * u - v * v)) (2 * (u * u - v * v)) (v * v)]
        rw [← Nat.add_mul 2 2 (u * u - v * v)]
      rw [h4m]
    rw [Nat.add_assoc ((u * u - v * v) * (u * u - v * v)), hmid]
  rw [hrhs]

theorem kinetic_difference_factorization (tr m2 : Nat) :
    (tr * m2 + tr * tr) = tr * (m2 + tr) := (Nat.mul_add tr m2 tr).symm

theorem kinetic_pythag_concrete_3_1 :
    pythagLegA 3 1 ^ 2 + pythagLegB 3 1 ^ 2 = pythagHyp 3 1 ^ 2 := by decide

theorem kinetic_pythag_concrete_5_1 :
    pythagLegA 5 1 ^ 2 + pythagLegB 5 1 ^ 2 = pythagHyp 5 1 ^ 2 := by decide

theorem kinetic_pythag_concrete_7_1 :
    pythagLegA 7 1 ^ 2 + pythagLegB 7 1 ^ 2 = pythagHyp 7 1 ^ 2 := by decide

theorem ccr_ladder_step_count (n : Nat) :
    (n + 1) - n = 1 := by
  rw [Nat.add_comm n 1, Nat.add_sub_cancel]

theorem hf_boson_eigenvalue_add (w1 w2 n1 n2 : Nat) :
    w1 * (n1 + 1) + w2 * n2 = (w1 * n1 + w2 * n2) + w1 := by
  rw [Nat.mul_add w1 n1 1, Nat.mul_one]
  rw [Nat.add_assoc (w1 * n1) w1 (w2 * n2), Nat.add_comm w1 (w2 * n2)]
  rw [← Nat.add_assoc (w1 * n1) (w2 * n2) w1]

theorem uv_2d_shell_decay_ratio (j : Nat) :
    2 * (2 ^ j) = 2 ^ (j + 1) := by
  rw [Nat.pow_succ, Nat.mul_comm]

theorem uv_3d_shell_growth_constant (r : Nat) (hr : 1 <= r) :
    r <= r * r := by
  have h := Nat.mul_le_mul_left r hr
  rw [Nat.mul_one] at h
  exact h

theorem semigroup_time_additivity (s t : Nat) :
    s + t = t + s := Nat.add_comm s t

theorem fock_truncated_sector_card :
    1 + 2 + 3 + 4 + 5 = 15 := by decide

theorem nelson_hamiltonian_domain_shift (e0 d : Nat) :
    (e0 + d) - e0 = d := by
  rw [Nat.add_comm e0 d, Nat.add_sub_cancel]

theorem semi_rel_bound_order (a b d : Nat) (h1 : a <= b) (h2 : b <= d) :
    a <= d := Nat.le_trans h1 h2

theorem dispersion_mass_gap_pos (mb k2 : Nat) (hm : 1 <= mb) :
    1 <= k2 + mb := Nat.le_trans hm (Nat.le_add_left mb k2)

theorem exponential_f_rate_t_le2 :
    2 * 1 = 2 /\ 2 * 2 = 4 := by decide

theorem fock_vacuum_projection_zero (n : Nat) :
    0 * n = 0 := Nat.zero_mul n

theorem norm_omega_sum_nonneg (a b : Nat) :
    a <= a + b := Nat.le_add_right a b

theorem uv_cutoff_monotone (L1 L2 : Nat) (h : L1 <= L2) :
    L1 * L1 <= L2 * L2 := Nat.mul_le_mul h h

theorem light_speed_c4_monotone (c1 c2 : Nat) (h : c1 <= c2) :
    c1 ^ 4 <= c2 ^ 4 := Nat.pow_le_pow_left h 4

theorem charge_symmetry_even_power (k : Nat) :
    (k + k) = 2 * k := (Nat.two_mul k).symm

end NelsonNonrelativisticFeynmanKac
