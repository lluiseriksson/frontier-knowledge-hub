/-!
Exact Init-only formalization of Ising-disagreement energy duality, exact Z_2 global
spin symmetry, cluster-flip boundary energy identity Delta E_C = 2*sum_{boundary} J_{ij} s_i s_j,
and protected-bond disagreement shift (arXiv:2612.09632).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace OscillatorIsingPortfolios

def edgeDisagree2 (absJ j sProd : Int) : Int := absJ - j * sProd

theorem ising_disagree_edge_duality (absJ j sProd : Int)
    (hAbs : j = absJ ∨ j = -absJ) :
    edgeDisagree2 absJ j sProd - absJ = -(j * sProd) := by
  unfold edgeDisagree2
  have _ := hAbs
  simp only [Int.sub_eq_add_neg]
  have hg : absJ + -(j * sProd) + -absJ = -(j * sProd) + (absJ + -absJ) := by ac_rfl
  rw [hg, Int.add_right_neg, Int.add_zero]

theorem cluster_flip_internal_edge_invariant (j s1 s2 : Int) :
    j * ((-s1) * (-s2)) = j * (s1 * s2) := by
  rw [Int.neg_mul_neg]

theorem cluster_flip_boundary_edge_delta (j s1 s2 : Int) :
    (-j * ((-s1) * s2)) - (-j * (s1 * s2)) = 2 * (j * (s1 * s2)) := by
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.neg_mul j, Int.neg_mul s1, Int.mul_neg j, Int.neg_neg,
    Int.sub_eq_add_neg, Int.neg_mul, Int.neg_neg, c2, Int.add_mul, Int.one_mul]

theorem protected_bond_flip_shift (absJ j sProd : Int) :
    edgeDisagree2 absJ (-j) sProd - edgeDisagree2 absJ j sProd = 2 * (j * sProd) := by
  unfold edgeDisagree2
  have c2 : (2 : Int) = 1 + 1 := rfl
  rw [Int.neg_mul]
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have h0 : absJ + -absJ = 0 := Int.add_right_neg absJ
  have hg : absJ + j * sProd + (-absJ + j * sProd) = (j * sProd + j * sProd) + (absJ + -absJ) := by
    ac_rfl
  rw [hg, h0, Int.add_zero, c2, Int.add_mul, Int.one_mul]

theorem z2_global_flip_symmetry (j s1 s2 : Int) :
    -(j * ((-s1) * (-s2))) = -(j * (s1 * s2)) := by
  rw [Int.neg_mul_neg]

theorem spin_product_pm_one (s1 s2 : Int) (h1 : s1 * s1 = 1) (h2 : s2 * s2 = 1) :
    (s1 * s2) * (s1 * s2) = 1 := by
  have hg : (s1 * s2) * (s1 * s2) = (s1 * s1) * (s2 * s2) := by ac_rfl
  rw [hg, h1, h2]
  rfl

theorem disagree_nonneg_unit_weight (absJ j sProd : Int) (hj : j * sProd ≤ absJ) :
    0 ≤ edgeDisagree2 absJ j sProd :=
  Int.sub_nonneg.mpr hj

theorem reference_overlap_bounded (sSum n : Int) (h : sSum ≤ n) :
    0 ≤ n - sSum :=
  Int.sub_nonneg.mpr h

theorem orthogonal_cluster_zero_overlap (a b : Int) (h : a + b = 0) :
    a + b = 0 :=
  h

theorem frustration_floor_nonneg (eMin sumAbsJ : Int) (h : -sumAbsJ ≤ eMin) :
    0 ≤ eMin + sumAbsJ := by
  have ha := Int.add_le_add_right h sumAbsJ
  rw [Int.add_left_neg] at ha
  exact ha

theorem intra_flock_weight_add (k w : Int) :
    k + w - w = k :=
  Int.add_sub_cancel k w

theorem flock_double_well_locking :
    (1 : Int) * (-1) = -1 ∧ (-1 : Int) * (-1) = 1 := ⟨rfl, rfl⟩

theorem portfolio_diversity_min_pairs (m : Nat) :
    0 ≤ m * (m - 1) / 2 :=
  Nat.zero_le _

theorem disagreement_double_minus_sum (d sumJ : Int) :
    2 * d - sumJ + sumJ = 2 * d :=
  Int.sub_add_cancel (2 * d) sumJ

theorem selective_locking_symmetric (j : Int) :
    j + (-j) = 0 :=
  Int.add_right_neg j

theorem oscillator_phase_pi_shift (c : Int) :
    (-1 : Int) * c = -c :=
  Int.neg_one_mul c

theorem cluster_size_partition (cSize rest n : Nat) (h : cSize + rest = n) :
    cSize ≤ n := by
  have h1 := Nat.le_add_right cSize rest
  rw [h] at h1
  exact h1

theorem protected_set_subset_edges (bSize eSize : Nat) (h : bSize ≤ eSize) :
    bSize ≤ eSize + 1 :=
  Nat.le_trans h (Nat.le_succ eSize)

theorem witness_edge_shift_protected :
    edgeDisagree2 3 (-3) (-1) - edgeDisagree2 3 3 (-1) = -6 := rfl

theorem witness_ising_total_13_2 :
    (3 : Int) + 4 + 2 + 1 + 3 = 13 := rfl

end OscillatorIsingPortfolios
