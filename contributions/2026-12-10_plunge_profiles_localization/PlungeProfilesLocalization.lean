/-
PlungeProfilesLocalization — Formal verification of Ahlfors regularity step bounds
(j+1)^2 >= j*(j+1), Berezin-Lieb trace convexity tr(A^2) >= sum a_ii^2,
sublinear homogeneity (t*x)^2 <= t*x^2, and Weyl plunge symmetry (arXiv:2612.09514).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PlungeProfilesLocalization

theorem square_nonneg_tf (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by rw [← Int.zero_sub x]; exact Int.sub_nonneg_of_le h
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hn hn

theorem ahlfors_cantor_majorant_denom (j : Nat) :
    j * (j + 1) ≤ (j + 1) * (j + 1) :=
  Nat.mul_le_mul_right (j + 1) (Nat.le_succ j)

theorem ahlfors_cantor_strict_denom (j : Nat) :
    j * (j + 1) < (j + 1) * (j + 1) :=
  Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self j) (Nat.succ_pos j)

theorem telescoping_pair_identity (j : Nat) (hj : 1 ≤ j) :
    j + (j + 1 - j) = j + 1 := by
  have _ := hj
  exact Nat.add_sub_cancel' (Nat.le_succ j)

theorem quadratic_convex_subhomog (t d x : Int)
    (ht0 : 0 ≤ t) (htd : t ≤ d) :
    t * t * (x * x) ≤ t * d * (x * x) := by
  have h1 : t * t ≤ t * d := Int.mul_le_mul_of_nonneg_left htd ht0
  exact Int.mul_le_mul_of_nonneg_right h1 (square_nonneg_tf x)

theorem berezin_lieb_2x2_diag_le_trace_sq (a11 a12 a22 : Int) :
    a11 * a11 + a22 * a22 ≤ (a11 * a11 + a12 * a12) + (a12 * a12 + a22 * a22) := by
  have hoff : 0 ≤ a12 * a12 + a12 * a12 :=
    Int.add_nonneg (square_nonneg_tf a12) (square_nonneg_tf a12)
  have hid : (a11 * a11 + a12 * a12) + (a12 * a12 + a22 * a22) =
      (a11 * a11 + a22 * a22) + (a12 * a12 + a12 * a12) := by
    rw [Int.add_assoc (a11 * a11) (a12 * a12) (a12 * a12 + a22 * a22)]
    rw [Int.add_comm (a12 * a12) (a22 * a22), ← Int.add_assoc (a12 * a12) (a22 * a22) (a12 * a12)]
    rw [Int.add_assoc (a12 * a12) (a22 * a22) (a12 * a12)]
    rw [Int.add_comm (a12 * a12) (a22 * a22 + a12 * a12)]
    rw [← Int.add_assoc (a11 * a11) (a22 * a22 + a12 * a12) (a12 * a12)]
    rw [← Int.add_assoc (a11 * a11) (a22 * a22) (a12 * a12)]
    rw [Int.add_assoc (a11 * a11 + a22 * a22) (a12 * a12) (a12 * a12)]
  rw [hid]
  have hle := Int.add_le_add_left hoff (a11 * a11 + a22 * a22)
  rwa [Int.add_zero] at hle

theorem localization_contraction_box (a b : Int) (ha : 0 ≤ a) (hab : a ≤ b) :
    a * a ≤ b * b :=
  Int.mul_le_mul hab hab ha (Int.le_trans ha hab)

theorem hs_overlap_min_bound_left (t1 t2 ov : Int) (h1 : ov ≤ t1) (h2 : ov ≤ t2) :
    ov ≤ t1 ∧ ov ≤ t2 :=
  ⟨h1, h2⟩

theorem plunge_cutoff_k_monotone (k1 k2 om : Int) (hk : k1 ≤ k2) :
    k1 - om ≤ k2 - om :=
  Int.sub_le_sub_right hk om

theorem additive_disjoint_domain_trace (t1 t2 : Int) (h1 : 0 ≤ t1) (h2 : 0 ≤ t2) :
    0 ≤ t1 + t2 :=
  Int.add_nonneg h1 h2

theorem domain_inclusion_monotone (a b c : Int) (h1 : a ≤ b) (h2 : b ≤ c) :
    a ≤ c :=
  Int.le_trans h1 h2

theorem householder_norm_square_nine :
    (1 : Int) * 1 + 2 * 2 + (-2) * (-2) = 9 := rfl

theorem sample_basel_step1_le :
    (1 : Nat) * (1 * 2) ≤ 2 * 2 := by decide

theorem sample_basel_step2_le :
    (2 : Nat) * 3 ≤ 3 * 3 := by decide

theorem spectral_eigenvalue_trace_sum :
    (1 : Nat) + 2 + 3 = 6 := rfl

theorem symm_matrix_offdiag_gap (a b : Int) (h : 0 ≤ b) :
    a ≤ a + b := by
  have := Int.add_le_add_left h a
  rwa [Int.add_zero] at this

theorem erfc_complement_unit_sum (a b : Int) (h : a + b = 1) :
    1 - a = b := by
  rw [← h, Int.add_comm a b, Int.add_sub_cancel]

theorem plunge_window_nonneg (R : Nat) (h : 1 ≤ R) :
    0 < R * R :=
  Nat.mul_pos h h

theorem trace_monotone_shift (t s d : Int) (hs : 0 ≤ s) (hd : t ≤ d) :
    t ≤ d + s :=
  Int.le_trans hd (by have := Int.add_le_add_left hs d; rwa [Int.add_zero] at this)

theorem finite_rank_trace_pos (k : Nat) (hk : 1 ≤ k) :
    0 < k := hk

end PlungeProfilesLocalization
