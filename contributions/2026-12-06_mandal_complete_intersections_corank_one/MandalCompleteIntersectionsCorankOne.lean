namespace MandalCompleteIntersectionsCorankOne

/-- Corank of projective module Q of rank d - 1 over dim d algebra is 1. -/
theorem corank_one_definition (d : Nat) (h : d >= 1) : d - (d - 1) = 1 := by
  have hk : (d - 1) + 1 = d := Nat.sub_add_cancel h
  have hs : (d - 1) + 1 - (d - 1) = 1 := by
    rw [Nat.add_comm (d - 1) 1, Nat.add_sub_cancel]
  exact Eq.trans (congrArg (fun x => x - (d - 1)) hk.symm) hs

theorem quotient_corank_one_dim (d : Nat) (h : d >= 2) : (d - 1) - (d - 2) = 1 := by
  have h1 : (d - 2) + 1 = d - 1 := by
    have hsub : 1 + 1 <= d := h
    have hd2 : (d - 2) + 2 = d := Nat.sub_add_cancel hsub
    have hre : ((d - 2) + 1) + 1 = (d - 2) + 2 := Nat.add_assoc (d - 2) 1 1
    have hd1 : (d - 1) + 1 = d := Nat.sub_add_cancel (Nat.le_trans (Nat.le_succ 1) hsub)
    have heq : ((d - 2) + 1) + 1 = (d - 1) + 1 := Eq.trans hre (Eq.trans hd2 hd1.symm)
    exact Nat.succ.inj heq
  have hs : ((d - 2) + 1) - (d - 2) = 1 := by
    rw [Nat.add_comm (d - 2) 1, Nat.add_sub_cancel]
  exact Eq.trans (congrArg (fun x => x - (d - 2)) h1.symm) hs

theorem bass_cancellation_bound (r d : Nat) (h : r >= d + 1) : r > d :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self d) h

theorem mohan_kumar_corank_two (p : Nat) : (p + 2) - p = 2 := by
  rw [Nat.add_comm p 2, Nat.add_sub_cancel]

theorem stably_free_cancellation_add (q a : Nat) : (q + 1) + a = q + (a + 1) := by
  rw [Nat.add_assoc q 1 a, Nat.add_comm 1 a]

theorem complete_intersection_height_step (d : Nat) (h : d >= 3) : d - 1 >= 2 := by
  cases d with
  | zero => contradiction
  | succ k => exact Nat.le_of_succ_le_succ h

theorem koszul_alternating_pair (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem dhorajia_keshari_prime_ge_dim (p d : Nat) (h1 : p >= d) (h2 : d >= 4) : p >= 4 :=
  Nat.le_trans h2 h1

theorem splitting_surplus_two (q0 : Nat) : (q0 + 1) + 1 = q0 + 2 :=
  Nat.add_assoc q0 1 1

theorem suslin_stable_rank_dim (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem top_chern_zero_cycle_deg (d : Nat) : d * 1 = d :=
  Nat.mul_one d

theorem normal_ring_dim_three : 3 - 1 = 2 := rfl

theorem two_out_of_three_k0_sum (a b c : Int) (h : a + b = c) : c - b = a := by
  rw [← h, Int.add_sub_cancel]

theorem projective_module_rank_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem nonzero_divisor_drop (d : Nat) (h : d >= 1) : d - 1 < d := by
  have hk : (d - 1) + 1 = d := Nat.sub_add_cancel h
  rw [← hk]
  exact Nat.lt_succ_self (d - 1)

theorem ideal_coprime_sum : 1 + 0 = 1 := rfl

theorem euler_cycle_alternating_sign : (-1 : Int) + 1 = 0 :=
  Int.add_left_neg 1

theorem murthy_filtration_subset (f k : Nat) (h : f <= k) : f <= k + 1 :=
  Nat.le_trans h (Nat.le_succ k)

theorem affine_algebra_free_summand (n : Nat) : n + 1 >= 1 :=
  Nat.le_add_left 1 n

theorem lci_codimension_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

end MandalCompleteIntersectionsCorankOne
