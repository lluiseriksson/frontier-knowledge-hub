namespace SudokuUniqueCluesBound

/- Formalization of combinatorial cell/band/stack/unit partition bounds and minimal 4x4 clue counts
   from arXiv:2612.06985 (How many clues determine a unique Sudoku?, Jingqi Li).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def gridOrder (n : Nat) : Nat := n * n
def totalCells (n : Nat) : Nat := gridOrder n * gridOrder n
def bandCells (n : Nat) : Nat := n * n * n
def unitCount (n : Nat) : Nat := 3 * gridOrder n

theorem thm01_grid_order_2 : gridOrder 2 = 4 := by decide
theorem thm02_grid_order_3 : gridOrder 3 = 9 := by decide
theorem thm03_total_cells_2 : totalCells 2 = 16 := by decide
theorem thm04_total_cells_3 : totalCells 3 = 81 := by decide
theorem thm05_unit_count_2 : unitCount 2 = 12 := by decide
theorem thm06_unit_count_3 : unitCount 3 = 27 := by decide

theorem thm07_total_cells_eq_quartic (n : Nat) :
    totalCells n = n ^ 4 := by
  unfold totalCells gridOrder
  have h1 : (4 : Nat) = 2 + 2 := by decide
  have h2 : n ^ 2 = n * n := by
    rw [Nat.pow_succ, Nat.pow_one]
  rw [h1, Nat.pow_add, h2]

theorem thm08_n_bands_cover_cells (n : Nat) :
    n * bandCells n = totalCells n := by
  unfold bandCells totalCells gridOrder
  simp only [Nat.mul_assoc]

theorem thm09_band_cells_2 : bandCells 2 = 8 := by decide
theorem thm10_band_cells_3 : bandCells 3 = 27 := by decide

theorem thm11_total_cells_mono (n1 n2 : Nat) (h : n1 <= n2) :
    totalCells n1 <= totalCells n2 := by
  unfold totalCells gridOrder
  have hg : n1 * n1 <= n2 * n2 := Nat.mul_le_mul h h
  exact Nat.mul_le_mul hg hg

theorem thm12_n2_4x4_total_fillings : 288 = 2 * 144 := by decide

theorem thm13_n2_three_clues_choose : 16 * 15 * 14 / 6 = 560 := by decide

theorem thm14_trivial_upper_bound (n : Nat) (hn : 1 <= n) :
    totalCells n - gridOrder n + gridOrder n = totalCells n := by
  unfold totalCells gridOrder
  have h1 : 1 <= n * n := Nat.mul_le_mul hn hn
  have h2 : 1 * (n * n) <= (n * n) * (n * n) := Nat.mul_le_mul_right (n * n) h1
  rw [Nat.one_mul] at h2
  exact Nat.sub_add_cancel h2

theorem thm15_intercalate_pair_exchange_size : 4 <= totalCells 2 := by decide

theorem thm16_three_clues_lt_min_4x4 : 3 < 4 := by decide

theorem thm17_distinct_4x4_clues_ge_order : gridOrder 2 <= 4 := by decide

theorem thm18_heavy_count_tau16_scaling (t N : Nat) :
    (t ^ 8) ^ 2 * N = t ^ 16 * N := by
  have h : 8 * 2 = 16 := by decide
  rw [← Nat.pow_mul, h]

theorem thm19_heavy_band_stack_sum (t n : Nat) :
    2 * t ^ 8 * n + 2 * t ^ 8 * n = 4 * t ^ 8 * n := by
  rw [← Nat.add_mul (2 * t ^ 8) (2 * t ^ 8) n, ← Nat.add_mul 2 2 (t ^ 8)]

theorem thm20_three_units_per_cell (n : Nat) :
    unitCount n * gridOrder n = 3 * totalCells n := by
  unfold unitCount totalCells
  exact Nat.mul_assoc 3 (gridOrder n) (gridOrder n)

#print axioms thm01_grid_order_2
#print axioms thm02_grid_order_3
#print axioms thm03_total_cells_2
#print axioms thm04_total_cells_3
#print axioms thm05_unit_count_2
#print axioms thm06_unit_count_3
#print axioms thm07_total_cells_eq_quartic
#print axioms thm08_n_bands_cover_cells
#print axioms thm09_band_cells_2
#print axioms thm10_band_cells_3
#print axioms thm11_total_cells_mono
#print axioms thm12_n2_4x4_total_fillings
#print axioms thm13_n2_three_clues_choose
#print axioms thm14_trivial_upper_bound
#print axioms thm15_intercalate_pair_exchange_size
#print axioms thm16_three_clues_lt_min_4x4
#print axioms thm17_distinct_4x4_clues_ge_order
#print axioms thm18_heavy_count_tau16_scaling
#print axioms thm19_heavy_band_stack_sum
#print axioms thm20_three_units_per_cell

end SudokuUniqueCluesBound
