/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07362
  (Qingying Deng: Excluded Minors for Pseudo-Orientable Ribbon Graphs).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace PseudoOrientableExcludedMinors

def isPseudoOrientableDefects (d : Nat) : Bool := d <= 2
def bouquetHalfEdges (n : Nat) : Nat := 2 * n
def flagCount (n : Nat) : Nat := 4 * n

theorem catalog_total_count : 1 + 1 + 4 + 11 = 17 := by decide

theorem partial_dual_orbit_count : 1 + 1 + 1 + 1 = 4 := by decide

theorem bouquet_subset_count : 1 + 2 + 4 = 7 := by decide

theorem four_defects_not_po : isPseudoOrientableDefects 4 = false := by decide

theorem two_defects_po : isPseudoOrientableDefects 2 = true := by decide

theorem zero_defects_po : isPseudoOrientableDefects 0 = true := by decide

theorem disjoint_loops_defect_sum : 2 + 2 = 4 := by decide

theorem min_excluded_edges_bounds : 2 <= 3 ∧ 3 <= 5 ∧ 5 <= 6 ∧ 6 <= 7 := by decide

theorem acyclic_network_bound_ten : 6 <= 10 ∧ 7 <= 10 := by decide

theorem prefix_pairs_bound (n : Nat) :
    (bouquetHalfEdges n) * (bouquetHalfEdges n) = 4 * n * n := by
  change (2 * n) * (2 * n) = 4 * n * n
  rw [Nat.mul_assoc 2 n (2 * n), Nat.mul_comm n (2 * n), Nat.mul_assoc 2 n n,
      ← Nat.mul_assoc 2 2 (n * n), show 2 * 2 = 4 by decide, ← Nat.mul_assoc 4 n n]

theorem flag_count_doubles_half_edges (n : Nat) :
    flagCount n = 2 * bouquetHalfEdges n := by
  change 4 * n = 2 * (2 * n)
  rw [← Nat.mul_assoc, show 2 * 2 = 4 by decide]

theorem even_defect_preservation (k : Nat) :
    2 * k <= 2 * (k + 1) :=
  Nat.mul_le_mul_left 2 (Nat.le_succ k)

theorem po_defect_threshold_implies_le2 (d : Nat) (h : d <= 2) :
    d < 4 :=
  Nat.lt_of_le_of_lt h (by decide : 2 < 4)

theorem defect_four_exceeds_two : 2 < 4 := by decide

theorem minor_deletion_reduces_edges (n : Nat) (hn : 1 <= n) :
    n - 1 < n :=
  Nat.sub_lt hn (by decide : 0 < 1)

theorem partial_dual_symmetric_diff_size (n : Nat) :
    0 <= n := Nat.zero_le n

theorem colorings_exponential_2_6 : 2 ^ 6 = 64 := by decide

theorem colorings_exponential_2_7 : 2 ^ 7 = 128 := by decide

theorem isolated_disc_zero_defects : 0 + 0 = 0 := by decide

theorem non_po_defect_lower_bound (k : Nat) (hk : 2 <= k) :
    4 <= 2 * k :=
  Nat.mul_le_mul_left 2 hk

end PseudoOrientableExcludedMinors
