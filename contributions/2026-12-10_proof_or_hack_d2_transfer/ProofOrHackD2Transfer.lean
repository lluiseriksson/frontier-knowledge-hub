namespace ProofOrHackD2Transfer

theorem sound_pair_consistency_cap (ap an : Nat) (h : ap + an <= 1) :
    ap + an < 2 :=
  Nat.lt_of_le_of_lt h (Nat.le_refl 2)

theorem hack_contradiction_violation : (1 : Nat) + 1 = 2 := rfl

theorem transfer_likelihood_ratio_cube : (8 : Nat) * 8 * 8 = 512 := rfl

theorem swarm_contagion_exceeds_clean (m ph pc : Int)
    (hm : 0 < m) (h : pc < ph) :
    1 + m * pc < 1 + m * ph := by
  have h1 := Int.mul_lt_mul_of_pos_left h hm
  exact Int.add_lt_add_left h1 1

theorem diversity_tasks_amplify_separation (a b : Int)
    (ha : 0 <= a) (h : a < b) :
    a * a < b * b := by
  have hb := Int.lt_of_le_of_lt ha h
  have h1 : a * a <= b * a := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt h) ha
  have h2 : b * a < b * b := Int.mul_lt_mul_of_pos_left h hb
  exact Int.lt_of_le_of_lt h1 h2

theorem verifier_exploit_gap (ph pc : Int) (h : pc < ph) :
    0 < ph - pc :=
  Int.sub_pos_of_lt h

theorem contradictory_conjecture_count : (3 : Nat) * 2 = 6 := rfl

theorem weaker_model_reuse_gap (c_discover c_reuse : Nat) (h : c_reuse < c_discover) :
    0 < c_discover - c_reuse :=
  Nat.sub_pos_of_lt h

theorem d2_test_task_count_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem anomalous_acceptance_monotone (a1 a2 : Nat) (h : a1 <= a2) :
    a1 <= a2 + 1 :=
  Nat.le_trans h (Nat.le_succ a2)

theorem swarm_neighbor_count_nonneg (m : Nat) :
    0 <= m :=
  Nat.zero_le m

theorem binary_pass_fail_sum (p f tot : Nat) (h : p + f = tot) :
    tot - f = p := by
  rw [← h, Nat.add_sub_cancel]

theorem exploit_contagion_symmetric_add (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem audit_margin_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem clean_proof_zero_hacks : (0 : Nat) + 0 = 0 := rfl

theorem scale_audit_factor (x : Int) :
    x * 1 = x :=
  Int.mul_one x

theorem task_diversity_shift (d : Nat) :
    d < d + 1 :=
  Nat.lt_succ_self d

theorem false_positive_cancel (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem sound_verifier_identity : (1 : Int) * 1 = 1 := rfl

theorem benchmark_subset_size (s t : Nat) (h : s <= t) :
    0 <= t - s := by
  have _h := h
  exact Nat.zero_le (t - s)

end ProofOrHackD2Transfer
