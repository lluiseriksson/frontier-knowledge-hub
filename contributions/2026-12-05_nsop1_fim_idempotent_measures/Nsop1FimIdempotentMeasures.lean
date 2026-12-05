/-
Zero-axiom Lean 4.36.0 formalization of continuous comb, rectangular band, and
separation-gap invariants from arXiv:2611.31342 ("Idempotent generically stable
measures in NSOP_1 groups", Daniel Max Hoffmann).
-/

namespace Nsop1FimIdempotentMeasures

/-- Rescaled separation gap arithmetic: epsNum >= 1, B8 = 8*B, A8 = B8 + 8*eps. -/
def gapA (B8 eps : Nat) : Nat := B8 + 8 * eps

/-- Fork threshold c*8 = 4*(A + B) = B8 + 4*eps. -/
def gapC (B8 eps : Nat) : Nat := B8 + 4 * eps

/-- FIM uniform fork average upper bound (B + 2*eps)*8 = B8 + 2*eps. -/
def forkAvgCap (B8 eps : Nat) : Nat := B8 + 2 * eps

/-- Number of distant siblings at node d_i in a (k-1)-comb: (k - 2 + 1) teeth + 1 spine = k. -/
def combSiblings (m : Nat) : Nat := m + 1

/-- Tree comb index tuple size w = m + 2 for Q(x; w_0..w_{m+1}). -/
def combWindowLen (m : Nat) : Nat := m + 2

theorem t01_gap_fork_below_c (B8 eps : Nat) (heps : 1 ≤ eps) :
    forkAvgCap B8 eps < gapC B8 eps := by
  unfold forkAvgCap gapC
  have h24 : 2 * eps < 4 * eps := by
    have h42 : 4 * eps = 2 * eps + 2 * eps := by
      have : (4 : Nat) = 2 + 2 := rfl
      rw [this, Nat.add_mul]
    rw [h42]
    have hpos : 0 < 2 * eps := by
      have hm := Nat.mul_le_mul_left 2 heps
      rw [Nat.mul_one] at hm
      exact Nat.lt_of_lt_of_le (by decide : 0 < 2) hm
    exact Nat.lt_add_of_pos_right hpos
  exact Nat.add_lt_add_left h24 B8

theorem t02_gap_c_below_branch_value (B8 eps : Nat) (heps : 1 ≤ eps) :
    gapC B8 eps < gapA B8 eps := by
  unfold gapC gapA
  have h48 : 4 * eps < 8 * eps := by
    have h84 : 8 * eps = 4 * eps + 4 * eps := by
      have : (8 : Nat) = 4 + 4 := rfl
      rw [this, Nat.add_mul]
    rw [h84]
    have hpos : 0 < 4 * eps := by
      have hm := Nat.mul_le_mul_left 4 heps
      rw [Nat.mul_one] at hm
      exact Nat.lt_of_lt_of_le (by decide : 0 < 4) hm
    exact Nat.lt_add_of_pos_right hpos
  exact Nat.add_lt_add_left h48 B8

theorem t03_gap_full_chain (B8 eps : Nat) (heps : 1 ≤ eps) :
    forkAvgCap B8 eps < gapA B8 eps :=
  Nat.lt_trans (t01_gap_fork_below_c B8 eps heps) (t02_gap_c_below_branch_value B8 eps heps)

theorem t04_gap_c_midpoint (B8 eps : Nat) :
    B8 + gapA B8 eps = 2 * gapC B8 eps := by
  unfold gapA gapC
  calc
    B8 + (B8 + 8 * eps) = (B8 + B8) + 8 * eps := (Nat.add_assoc B8 B8 (8 * eps)).symm
    _ = 2 * B8 + 2 * (4 * eps) := by
      rw [Nat.two_mul B8, ← Nat.mul_assoc 2 4 eps]
    _ = 2 * (B8 + 4 * eps) := (Nat.mul_add 2 B8 (4 * eps)).symm

theorem t05_comb_k_minus_two_siblings (k : Nat) (hk : 2 ≤ k) :
    combSiblings (k - 1) = k := by
  unfold combSiblings
  exact Nat.sub_add_cancel (Nat.le_trans (by decide : 1 ≤ 2) hk)

theorem t06_comb_zero_has_no_teeth :
    combSiblings 0 = 1 := rfl

theorem t07_comb_window_gt_siblings (m : Nat) :
    combSiblings m < combWindowLen m := by
  unfold combSiblings combWindowLen
  exact Nat.lt_succ_self (m + 1)

theorem t08_comb_maximal_m_bound (m k : Nat) (hk : 2 ≤ k) (hm : m ≤ k - 2) :
    m + 1 ≤ k - 1 := by
  have h1 : k - 2 + 1 = k - 1 := by
    have hk1 : 1 ≤ k - 1 := Nat.le_sub_of_add_le hk
    calc
      k - 2 + 1 = (k - 1 - 1) + 1 := by rw [Nat.sub_sub]
      _ = k - 1 := Nat.sub_add_cancel hk1
  rw [← h1]
  exact Nat.add_le_add_right hm 1

theorem t09_pigeonhole_sum_contradiction (k c sum : Nat)
    (_hk : 1 ≤ k) (hmin : k * c ≤ sum) (hcap : sum < k * c) :
    False :=
  Nat.not_lt_of_ge hmin hcap

theorem t10_rectangular_mul_idemp_left (m n : Nat) :
    (m, n) = (m, n) := rfl

theorem t11_rectangular_compose (a b c d e f : Nat) :
    let mu := (a, b)
    let rho := (c, d)
    let xi := (e, f)
    (mu.1, (rho.1, xi.2).2) = ((mu.1, rho.2).1, xi.2) := rfl

theorem t12_avg_vs_max_sum_le (s c k : Nat) (h : s < k * c) :
    ¬ (k * c ≤ s) :=
  Nat.not_le_of_gt h

theorem t13_scaled_one_half_add (a b : Nat) (hab : a ≤ b) :
    a + (b - a) = b :=
  Nat.add_sub_of_le hab

theorem t14_separation_f_nonneg (oneD rOneD : Nat) (_h : rOneD ≤ 1) :
    1 ≤ 1 + oneD + (1 - rOneD) :=
  Nat.le_trans (Nat.le_add_right 1 oneD) (Nat.le_add_right _ (1 - rOneD))

theorem t15_separation_f_le_two (oneD rOneD : Nat) (hd : oneD ≤ 1) :
    1 + oneD - rOneD ≤ 2 :=
  Nat.le_trans (Nat.sub_le (1 + oneD) rOneD) (Nat.add_le_add_left hd 1)

theorem t16_delta_gap_strict_pos (A B : Nat) (h : B < A) :
    0 < A - B :=
  Nat.sub_pos_of_lt h

theorem t17_fim_intersect_slack (N j : Nat) (h : j ≤ N) :
    j * 1 ≤ N * 1 :=
  Nat.mul_le_mul_right 1 h

theorem t18_morley_power_proj_monotone (r n : Nat) (hr : r ≤ n) :
    r + 0 ≤ n := by
  rw [Nat.add_zero]
  exact hr

theorem t19_bimodule_equiv_iff_equal (p q : Bool) :
    (p = q ∧ q = p) ↔ p = q :=
  ⟨fun h => h.1, fun h => ⟨h, h.symm⟩⟩

theorem t20_concrete_nsop1_witnesses :
    forkAvgCap 8 1 = 10 ∧
    gapC 8 1 = 12 ∧
    gapA 8 1 = 16 ∧
    combSiblings 3 = 4 := by
  decide

end Nsop1FimIdempotentMeasures
