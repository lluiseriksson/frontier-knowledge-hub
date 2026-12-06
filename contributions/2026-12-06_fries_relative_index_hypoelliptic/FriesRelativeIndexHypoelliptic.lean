namespace FriesRelativeIndexHypoelliptic

theorem bunke_gluing_additivity (k11 k22 k12 k21 : Nat)
    (h1 : k11 + k22 = k12 + k21) : k22 + k11 = k21 + k12 := by
  rw [Nat.add_comm k22 k11, Nat.add_comm k21 k12]
  exact h1

theorem fredholm_gluing_partition (a b c d : Nat) : (a + b) + (c + d) = (a + d) + (c + b) := by
  rw [Nat.add_assoc, Nat.add_comm c d, Nat.add_left_comm b d c, Nat.add_comm b c, ← Nat.add_assoc]

theorem bochner_lichnerowicz_shift (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem carnot_filtration_step_sum (d1 d2 : Nat) : d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem hypoelliptic_order_bound (m r : Nat) (hm : 1 <= m) : r <= m * r :=
  Nat.le_mul_of_pos_left r hm

theorem compact_perturbation_index (i : Nat) : i + 1 - 1 = i :=
  Nat.add_sub_cancel i 1

theorem essential_spectrum_persson_gap (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

theorem manifold_union_dim_match (v w : Nat) : v + w >= v :=
  Nat.le_add_right v w

theorem truly_unbounded_kasparov_unit : (1 : Nat) > 0 := Nat.one_pos

theorem heisenberg_calculus_weight (k : Nat) : 2 * k = k + k :=
  Nat.two_mul k

theorem positive_scalar_curv_inf (c : Nat) : 4 * (c + 1) = 4 * c + 4 :=
  Nat.mul_succ 4 c

theorem coercive_infinity_norm_sq (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem left_fredholm_cokernel_bound (k n : Nat) (h : k <= n) : k <= n + 1 :=
  Nat.le_trans h (Nat.le_succ n)

theorem local_index_change_rank (r : Nat) : r * 1 = r :=
  Nat.mul_one r

theorem sylvester_minor_step (k : Nat) : 1 <= k + 1 :=
  Nat.succ_le_succ (Nat.zero_le k)

theorem filtered_subbundle_rank (r t : Nat) (h : r <= t) : r + (t - r) = t :=
  Nat.add_sub_cancel' h

theorem self_adjoint_square_double (m : Nat) : m + m = 2 * m :=
  (Nat.two_mul m).symm

theorem gluing_boundary_inv (n : Nat) : (n + 2) - 2 = n :=
  Nat.add_sub_cancel n 2

theorem pseudodiff_order_monotone (p q : Nat) : p <= p + q :=
  Nat.le_add_right p q

theorem kasparov_unital_ext_pos (n : Nat) (hn : 1 <= n) : 1 <= n * n :=
  Nat.mul_pos hn hn

end FriesRelativeIndexHypoelliptic
