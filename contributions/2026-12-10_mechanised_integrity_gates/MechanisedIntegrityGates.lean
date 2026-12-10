namespace MechanisedIntegrityGates

theorem int_match_unique (x1 x2 v : Int) (h1 : x1 = v) (h2 : x2 = v) :
    x1 = x2 := by
  rw [h1, h2]

theorem single_perturbation_nonzero (x v : Int) (h : v < x) :
    0 < x - v :=
  Int.sub_pos_of_lt h

theorem clean_manuscript_zero_blocks (u e : Nat) (hu : u = 0) (he : e = 0) :
    u + e = 0 := by
  rw [hu, he]

theorem completeness_untraced_pos (u extra : Nat) (hu : 0 < u) :
    0 < u + extra :=
  Nat.lt_of_lt_of_le hu (Nat.le_add_right u extra)

theorem half_ulp_tolerance_pos (u : Int) (h : 0 < u) :
    0 < 2 * u :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) h

theorem soundness_count_preserved (u1 u2 : Nat) (h1 : u1 = 0) (h2 : u1 = u2) :
    u2 = 0 := by
  rw [← h2]
  exact h1

theorem ledger_size_add (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem boundary_tolerance_scale (d tol : Int)
    (h2 : d <= tol) :
    0 <= tol - d :=
  Int.sub_nonneg_of_le h2

theorem tolerance_nonneg_from_zero (d tol : Int)
    (h1 : 0 <= d) (h2 : d <= tol) :
    0 <= tol :=
  Int.le_trans h1 h2

theorem perturbed_gap_exceeds_tol (err tol : Int) (h : tol < err) :
    0 < err - tol :=
  Int.sub_pos_of_lt h

theorem block_count_monotone (u1 u2 : Nat) (h : u1 <= u2) :
    u1 + 1 <= u2 + 1 :=
  Nat.add_le_add_right h 1

theorem latex_error_triggers_block (u e : Nat) (he : 0 < e) :
    0 < u + e :=
  Nat.lt_of_lt_of_le he (Nat.le_add_left e u)

theorem integer_precision_zero : (0 : Nat) + 0 = 0 := rfl

theorem hash_digest_bits : (32 : Nat) * 8 = 256 := rfl

theorem verified_subset_le_total (v u n : Nat) (h : v + u = n) :
    v <= n := by
  have hle : v <= v + u := Nat.le_add_right v u
  rw [h] at hle
  exact hle

theorem verified_complement_formula (v u n : Nat) (h : v + u = n) :
    n - v = u := by
  rw [← h, Nat.add_sub_cancel_left]

theorem gate_three_stage_chain (s1 s2 s3 : Nat) :
    (s1 + s2) + s3 = s1 + (s2 + s3) :=
  Nat.add_assoc s1 s2 s3

theorem interval_bracket_ordered (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem double_rounding_slack (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 :=
  Int.add_nonneg h1 h2

theorem fabrication_zero_diff (v : Int) :
    v - v = 0 :=
  Int.sub_self v

end MechanisedIntegrityGates
