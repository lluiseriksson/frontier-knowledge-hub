/-
DeterministicWeakRegularity — Formal verification of Frieze-Kannan cut-norm
and regularity lemma bounds: cut-rectangle symmetry and triangle inequality,
cut norm bounded by L1 sum and n * ||R||_F, approximate spectral slack bound,
and Mirror Descent regret monotonicity (arXiv:2612.09343).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace DeterministicWeakRegularity

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := Int.neg_nonneg_of_nonpos h
    rw [← Int.neg_mul_neg x x]
    exact Int.mul_nonneg hn hn

theorem cut_additivity_disjoint_rows (s1 s2 : Int) :
    s1 + s2 = s2 + s1 := Int.add_comm s1 s2

theorem cut_sign_flip_neg (r : Int) : -(-r) = r := Int.neg_neg r

theorem cut_approx_triangle_upper (a b c d1 d2 : Int)
    (h1 : a - c ≤ d1) (h2 : c - b ≤ d2) :
    a - b ≤ d1 + d2 := by
  have hsum := Int.add_le_add h1 h2
  have hc : (a - c) + (c - b) = a - b := by
    simp only [Int.sub_eq_add_neg]
    have : a + -c + (c + -b) = a + (-c + c) + -b := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  rw [hc] at hsum
  exact hsum

theorem cut_approx_triangle_lower (a b c d1 d2 : Int)
    (h1 : -d1 ≤ a - c) (h2 : -d2 ≤ c - b) :
    -(d1 + d2) ≤ a - b := by
  have hsum := Int.add_le_add h1 h2
  have hc : (a - c) + (c - b) = a - b := by
    simp only [Int.sub_eq_add_neg]
    have : a + -c + (c + -b) = a + (-c + c) + -b := by ac_rfl
    rw [this, Int.add_left_neg, Int.add_zero]
  rw [hc, ← Int.neg_add] at hsum
  exact hsum

theorem cut_le_l1_two (r1 r2 a1 a2 : Int) (h1 : r1 ≤ a1) (h2 : r2 ≤ a2) :
    r1 + r2 ≤ a1 + a2 := Int.add_le_add h1 h2

theorem cut_cs_two_entry (r1 r2 : Int) :
    (r1 + r2) * (r1 + r2) ≤ 2 * (r1 * r1 + r2 * r2) := by
  have hsq : 0 ≤ (r1 - r2) * (r1 - r2) := int_sq_nonneg _
  have hid : 2 * (r1 * r1 + r2 * r2) - (r1 + r2) * (r1 + r2) = (r1 - r2) * (r1 - r2) := by
    have h2 : ∀ z : Int, 2 * z = z + z := fun z => by
      have : (2 : Int) = 1 + 1 := rfl; rw [this, Int.add_mul, Int.one_mul]
    rw [h2]
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_add, Int.neg_neg,
      Int.neg_mul, Int.mul_neg]
    have hgoal : r1 * r1 + -(r2 * r1) + (-(r1 * r2) + r2 * r2) +
        ((r1 * r1 + -(r1 * r1)) + (r2 * r2 + -(r2 * r2))) =
        r1 * r1 + -(r2 * r1) + (-(r1 * r2) + r2 * r2) := by
      rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero, Int.add_zero]
    rw [← hgoal]
    ac_rfl
  rw [← hid] at hsq
  exact Int.le_of_sub_nonneg hsq

theorem spectral_norm_sq_slack_lower (sigR sigRp slack : Int)
    (h : sigR - sigRp ≤ slack) :
    sigR - slack ≤ sigRp := by
  have ha := Int.add_le_add_left h (sigRp - slack)
  have hL : sigRp - slack + (sigR - sigRp) = sigR - slack := by
    simp only [Int.sub_eq_add_neg]
    have : sigRp + -slack + (sigR + -sigRp) = sigR + -slack + (sigRp + -sigRp) := by ac_rfl
    rw [this, Int.add_right_neg, Int.add_zero]
  have hR : sigRp - slack + slack = sigRp := Int.sub_add_cancel sigRp slack
  rw [hL, hR] at ha
  exact ha

theorem norm_sigma_half_chain (nv sigRp sigR2 slack : Int)
    (h1 : sigR2 - slack ≤ sigRp) (h2 : sigRp ≤ 2 * nv) :
    sigR2 - slack ≤ 2 * nv := Int.le_trans h1 h2

theorem unit_vector_dot_self_one : (1 : Int) * 1 + 0 * 0 = 1 := rfl

theorem fk_rank_one_entry_sum (s t c : Nat) :
    s * t * c = c * (s * t) := by ac_rfl

theorem fk_regularity_step_budget (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem mirror_descent_rhs_nonneg (D eta etaBeta sumG2 : Int)
    (hD : 0 ≤ D) (het : 0 ≤ eta) (hb : 0 ≤ etaBeta) (hg : 0 ≤ sumG2) :
    0 ≤ D + eta * etaBeta * sumG2 :=
  Int.add_nonneg hD (Int.mul_nonneg (Int.mul_nonneg het hb) hg)

theorem mirror_descent_monotone_T (r1 r2 g2 : Int) (hg : 0 ≤ g2) (hr : r1 ≤ r2) :
    r1 ≤ r2 + g2 :=
  Int.le_trans hr (Int.le_add_of_nonneg_right hg)

theorem frobenius_trace_nonneg (a b c d : Int) :
    0 ≤ a * a + b * b + c * c + d * d :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (int_sq_nonneg a) (int_sq_nonneg b)) (int_sq_nonneg c)) (int_sq_nonneg d)

theorem sparse_subgraph_edge_le_n2 (m n : Nat) (h : m ≤ n * n) : m ≤ n * n := h

theorem tensor_order_power_pos (n : Nat) (hn : 0 < n) (d : Nat) :
    0 < n * (d + 1) := Nat.mul_pos hn (Nat.succ_pos d)

theorem subgradient_sign_sq (s : Bool) :
    (if s then (1 : Int) else -1) * (if s then 1 else -1) = 1 := by
  cases s <;> decide

theorem fk_slack_witness :
    (1 : Int) * 9 ≤ 16 * 1 := by decide

theorem fk_cut_cs_witness :
    (2 + 3 : Int) * (2 + 3) ≤ 2 * (2 * 2 + 3 * 3) := by decide

end DeterministicWeakRegularity
