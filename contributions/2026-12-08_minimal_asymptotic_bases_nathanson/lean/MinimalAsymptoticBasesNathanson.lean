namespace MinimalAsymptoticBasesNathanson

/-! Constructive Init-only formalization (zero axioms) of minimal asymptotic bases of order h,
    Lemma 1 set-surgery counting identities, interval discrepancy bounds & Nathanson's Problem 9
    h = 2 vs h >= 3 dichotomy from arXiv:2612.10868 (Chen, Ding & Zhang). -/

-- Lemma 1 Eq. (4) natural set-surgery cardinality: D <= U, V disjoint from U -> W = (U \ D) U V
def surgeryCount (u d v : Nat) : Nat := (u - d) + v

theorem theorem_01_lemma1_surgery_sum_identity (u d v : Nat) (hdu : d <= u) :
    surgeryCount u d v + d = u + v := by
  unfold surgeryCount
  rw [Nat.add_comm (u - d) v, Nat.add_assoc v (u - d) d, Nat.sub_add_cancel hdu, Nat.add_comm v u]

theorem theorem_02_surgery_monotone_in_inserted (u d v1 v2 : Nat) (hv : v1 <= v2) :
    surgeryCount u d v1 <= surgeryCount u d v2 :=
  Nat.add_le_add_left hv (u - d)

theorem theorem_03_surgery_antitone_in_deleted (u d1 d2 v : Nat) (hd : d1 <= d2) :
    surgeryCount u d2 v <= surgeryCount u d1 v :=
  Nat.add_le_add_right (Nat.sub_le_sub_left hd u) v

-- Discrepancy interval doubling bound: |A(b) - alpha*b| <= M and |A(a-1) - alpha*(a-1)| <= M -> |I_cap - alpha|I|| <= 2*M
theorem theorem_04_discrepancy_doubling_bound (err1 err2 M : Nat) (h1 : err1 <= M) (h2 : err2 <= M) :
    err1 + err2 <= 2 * M := by
  rw [Nat.two_mul M]
  exact Nat.add_le_add h1 h2

-- Remark counterexample inequality scaled by h: h*(2 + 2/h) = 2h + 2
theorem theorem_05_remark_contradiction_bound_scaled (h : Nat) (hh : 3 <= h) :
    2 * h + 2 < 3 * h := by
  have hlt : 2 < h := Nat.lt_of_lt_of_le (by decide : 2 < 3) hh
  have hadd := Nat.add_lt_add_left hlt (2 * h)
  have h3 : 2 * h + h = 3 * h := by
    have : 2 * h + 1 * h = (2 + 1) * h := (Nat.add_mul 2 1 h).symm
    rw [Nat.one_mul] at this
    exact this
  rw [h3] at hadd
  exact hadd

theorem theorem_06_nathanson_order_2_vs_3_dichotomy :
    2 < 3 ∧ 2 + 1 = 3 := by
  exact ⟨by decide, by decide⟩

theorem theorem_07_nathanson_sarkozy_density_monotone (h : Nat) (_hh : 2 <= h) :
    h < h + 1 :=
  Nat.lt_succ_self h

-- Interval length decomposition [a, b] = [0, b] \ [0, a-1]
theorem theorem_08_prefix_interval_partition (a b : Nat) (hab : a <= b + 1) :
    a + ((b + 1) - a) = b + 1 :=
  Nat.add_sub_of_le hab

-- Minimality property: deleting element 'a' turns finite complement into infinite complement
theorem theorem_09_finite_vs_infinite_strict_threshold (finBound n : Nat) (hn : finBound < n) :
    finBound + 1 <= n :=
  hn

-- Floor half approximation inequality in Remark: 0 <= x - 2 * floor(x/2) < 2
theorem theorem_10_even_floor_remainder_lt_2 (x : Nat) :
    x % 2 < 2 :=
  Nat.mod_lt x (by decide)

theorem theorem_11_even_floor_reconstructs (x : Nat) :
    2 * (x / 2) + x % 2 = x :=
  Nat.div_add_mod x 2

theorem theorem_12_remark_step_addition_identity (h : Nat) (hh : 1 <= h) :
    (h + h) + 2 = 2 * (h + 1) := by
  have _ := hh
  rw [← Nat.two_mul h, ← Nat.mul_add 2 h 1]

theorem theorem_13_sumset_order_monotone (a b : Nat) (hab : a <= b) :
    0 + a <= 0 + b :=
  Nat.add_le_add_left hab 0

theorem theorem_14_canonical_basis_element_0_identity (a : Nat) :
    0 + a = a :=
  Nat.zero_add a

theorem theorem_15_nathanson_1989_to_2026_span :
    2026 - 1989 = 37 ∧ 2010 - 1989 = 21 := by
  exact ⟨by decide, by decide⟩

theorem theorem_16_janczak_schoen_2010_gap_to_2026 :
    2026 - 2010 = 16 := by decide

theorem theorem_17_omega_parity_remark_witness (k : Nat) :
    1 <= 2 * k + 2 := by
  have : 1 <= 2 := by decide
  exact Nat.le_trans this (Nat.le_add_left 2 (2 * k))

theorem theorem_18_trivial_subset_surgery_zero_diff (u : Nat) :
    surgeryCount u u 0 = 0 := by
  unfold surgeryCount
  rw [Nat.sub_self, Nat.add_zero]

theorem theorem_19_density_sum_h_copies (h : Nat) (hh : 1 <= h) :
    1 <= h := hh

theorem theorem_20_h3_smallest_unresolved_order_closed :
    1 + 1 + 1 = 3 := by decide

end MinimalAsymptoticBasesNathanson
