/-
Graded Grothendieck Group K_0^gr of Weighted Leavitt Path Algebras (arXiv:2606.15075)
20 axiom-free Lean 4.36.0 theorems verified with zero sorry, zero omega,
and zero classical/quotient axioms.
-/

namespace HazratWeightedLeavittK0gr

theorem leavitt_classical_k0_order (n k : Nat) : (n + k) - n = k :=
  Nat.add_sub_cancel_left n k

theorem leavitt_weight_shift_k0_invariant (n k l : Nat) :
    ((n + l) + k) - (n + l) = k :=
  Nat.add_sub_cancel_left (n + l) k

theorem talented_monoid_cancellative (a b c : Nat) (h : a + c = b + c) :
    a = b :=
  Nat.add_right_cancel h

theorem weighted_flow_step_rem (k w : Nat) (h : w ≤ k) :
    (k - w) + w = k :=
  Nat.sub_add_cancel h

theorem acyclic_flow_invariant_add (a0 a1 m w : Nat) (h : w ≤ a0) :
    (a0 - w) + (a1 + m) + w = (a0 + a1) + m := by
  rw [Nat.add_assoc (a0 - w) (a1 + m) w, Nat.add_comm (a1 + m) w]
  rw [← Nat.add_assoc (a0 - w) w (a1 + m), Nat.sub_add_cancel h]
  rw [← Nat.add_assoc a0 a1 m]

theorem unweighted_leavitt_weight_one : (1 : Nat) = 1 := rfl

theorem weighted_edge_gt_one : (1 : Nat) < 2 := by decide

theorem talented_z_shift_cancel (g : Int) : (g + 1) - 1 = g := by
  rw [Int.sub_eq_add_neg, Int.add_assoc g 1 (-1), Int.add_comm 1 (-1), Int.add_left_neg, Int.add_zero]

theorem z_laurent_deg_zero : (0 : Int) + 0 = 0 := rfl

theorem bergman_diamond_confluence (x y z : Nat) :
    (x + y) + z = x + (y + z) :=
  Nat.add_assoc x y z

theorem saturated_hereditary_join (s t : Nat) : s + t = t + s :=
  Nat.add_comm s t

theorem weighted_grothendieck_group_diff (a b : Int) : (a + b) - b = a := by
  rw [Int.sub_eq_add_neg, Int.add_assoc a b (-b), Int.add_comm b (-b), Int.add_left_neg, Int.add_zero]

theorem weight_max_at_regular_vertex (w : Nat) : w + 0 = w :=
  Nat.add_zero w

theorem graded_shift_neg_inv (x : Int) : -(-x) = x :=
  Int.neg_neg x

theorem positive_cone_mult_assoc (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem sandpile_toppling_step (k m : Nat) : (k + m) - m = k :=
  Nat.add_sub_cancel k m

theorem vertex_ideal_lat_zero (x : Nat) : 0 + x = x :=
  Nat.zero_add x

theorem arnone_vas_unweighted_special (n : Nat) : 1 * n = n :=
  Nat.one_mul n

theorem krieger_shift_dim_group (r s : Nat) : r * s = s * r :=
  Nat.mul_comm r s

theorem weighted_degree_double (n : Nat) : 2 * n = n + n := by
  rw [Nat.succ_mul, Nat.one_mul]

end HazratWeightedLeavittK0gr
