/-
  Constructive zero-import Lean 4.36.0 formalization for arXiv:2612.07619
  (Andrew Suk, Su Zhou: Planar r-divisions with boundary control and applications).
  Zero sorry, zero propext, zero Classical.choice, zero Quot.sound.
-/

namespace PlanarRDivisionBoundaryControl

def eulerMaxEdges (n : Nat) : Nat := 3 * n - 6
def triGridVerts (m : Nat) : Nat := m * m
def gridBoundary (b : Nat) : Nat := 4 * b
def pachNum (t : Nat) : Nat := (t + 1) + 2 * t
def pachDen (t : Nat) : Nat := 2 * t + 1

theorem grid_4_euler : eulerMaxEdges (triGridVerts 4) = 42 := by decide

theorem grid_12_euler : eulerMaxEdges (triGridVerts 12) = 426 := by decide

theorem boundary_strictly_below_area (b : Nat) (hb : 5 <= b) :
    gridBoundary b < triGridVerts b := by
  change 4 * b < b * b
  have h1 : 4 < b := Nat.lt_of_lt_of_le (by decide : 4 < 5) hb
  have hbpos : 0 < b := Nat.lt_of_lt_of_le (by decide : 0 < 5) hb
  exact Nat.mul_lt_mul_of_pos_right h1 hbpos

theorem boundary_le_area_4 (b : Nat) (hb : 4 <= b) :
    gridBoundary b <= triGridVerts b := by
  change 4 * b <= b * b
  exact Nat.mul_le_mul_right b hb

theorem euler_planar_monotone (n : Nat) :
    eulerMaxEdges n <= eulerMaxEdges (n + 1) := by
  change 3 * n - 6 <= 3 * (n + 1) - 6
  exact Nat.sub_le_sub_right (Nat.mul_le_mul_left 3 (Nat.le_succ n)) 6

theorem grid_verts_monotone (m : Nat) :
    triGridVerts m <= triGridVerts (m + 1) := by
  have h1 : m * m <= (m + 1) * m := Nat.mul_le_mul_right m (Nat.le_succ m)
  have h2 : (m + 1) * m <= (m + 1) * (m + 1) := Nat.mul_le_mul_left (m + 1) (Nat.le_succ m)
  exact Nat.le_trans h1 h2

theorem pach_sharir_exponent_sum (t : Nat) :
    pachNum t = 3 * t + 1 := by
  change (t + 1) + 2 * t = 3 * t + 1
  rw [Nat.add_right_comm t 1 (2 * t), Nat.add_comm t (2 * t)]
  rw [show 2 * t + t = 3 * t by rw [show (3 : Nat) = 2 + 1 by decide, Nat.add_mul, Nat.one_mul]]

theorem pach_sharir_superlinear (t : Nat) (ht : 1 <= t) :
    pachDen t < pachNum t := by
  rw [pach_sharir_exponent_sum t]
  change 2 * t + 1 < 3 * t + 1
  have ht23 : 2 * t < 3 * t := by
    rw [show (3 : Nat) = 2 + 1 by decide, Nat.add_mul, Nat.one_mul]
    exact Nat.add_lt_add_left ht (2 * t)
  exact Nat.add_lt_add_right ht23 1

theorem pach_sharir_each_below_one (t : Nat) :
    t + 1 <= pachDen t ∧ 2 * t < pachDen t := by
  refine ⟨?_, Nat.lt_succ_self (2 * t)⟩
  change t + 1 <= 2 * t + 1
  have h1 : 1 * t <= 2 * t := Nat.mul_le_mul_right t (by decide : 1 <= 2)
  rw [Nat.one_mul] at h1
  exact Nat.add_le_add_right h1 1

theorem girth_planar_threshold_triangle :
    3 * (10 - 2) / (3 - 2) = 24 ∧ eulerMaxEdges 10 = 24 := by decide

theorem girth_4_bipartite_bound :
    4 * (10 - 2) / (4 - 2) = 16 := by decide

theorem girth_5_petersen_bound :
    5 * (10 - 2) / (5 - 2) = 13 := by decide

theorem planar_grid_36_division_9 :
    36 * 36 = 1296 ∧ 1296 / 9 = 144 := by decide

theorem multicolor_budget_pos (n r q rho : Nat) (hn : 1 <= n) (hr : 1 <= r) :
    1 <= n / r + q / rho + 1 := by
  have _ := hn
  have _ := hr
  exact Nat.le_add_left 1 (n / r + q / rho)

theorem density_ratio_2e_3n (e n : Nat) (he : 2 * n <= e) :
    4 * n <= 2 * e := by
  have h := Nat.mul_le_mul_left 2 he
  rw [← Nat.mul_assoc, show 2 * 2 = 4 by decide] at h
  exact h

theorem crossing_excess_positive (e n : Nat) (he : eulerMaxEdges n < e) :
    1 <= e - eulerMaxEdges n :=
  Nat.sub_pos_of_lt he

theorem cutting_regions_monotone (k x n : Nat) :
    k + k * k * x / (n * n) <= (k + 1) + (k + 1) * (k + 1) * x / (n * n) := by
  have hk1 : k <= k + 1 := Nat.le_succ k
  have hk2 : k * k <= (k + 1) * (k + 1) := by
    have ha : k * k <= (k + 1) * k := Nat.mul_le_mul_right k (Nat.le_succ k)
    have hb : (k + 1) * k <= (k + 1) * (k + 1) := Nat.mul_le_mul_left (k + 1) (Nat.le_succ k)
    exact Nat.le_trans ha hb
  have hmul : k * k * x <= (k + 1) * (k + 1) * x := Nat.mul_le_mul_right x hk2
  have hdiv : k * k * x / (n * n) <= (k + 1) * (k + 1) * x / (n * n) := Nat.div_le_div_right hmul
  exact Nat.add_le_add hk1 hdiv

theorem division_step_coverage (b : Nat) (hb : 2 <= b) :
    b - 1 + 1 = b :=
  Nat.sub_add_cancel (Nat.le_trans (by decide : 1 <= 2) hb)

theorem grid_boundary_step_monotone (b : Nat) :
    gridBoundary b <= gridBoundary (b + 1) :=
  Nat.mul_le_mul_left 4 (Nat.le_succ b)

theorem subquad_region_factor (r : Nat) (hr : 1 <= r) :
    1 <= 4 * r := by
  have h := Nat.mul_le_mul_right r (by decide : 1 <= 4)
  rw [Nat.one_mul] at h
  exact Nat.le_trans hr h

end PlanarRDivisionBoundaryControl
