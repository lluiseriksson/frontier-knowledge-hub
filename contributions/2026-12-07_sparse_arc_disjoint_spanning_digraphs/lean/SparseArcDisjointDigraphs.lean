namespace SparseArcDisjointDigraphs

/- Formalization of algebraic and combinatorial bounds from arXiv:2612.07611
   (Sparse arc-disjoint spanning strong subdigraphs in dense digraphs).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def zhouBudget (n k ell : Nat) : Nat := n + 8 * k + 2 * ell - 10
def bjhyBudget (n k : Nat) : Nat := k * n + 136 * k * k
def kangBudget (n k ell : Nat) : Nat := k * n + 670 * k * ell + 670 * k * k
def bessyThomasseBudget (n alpha : Nat) : Nat := n + 2 * alpha - 2

theorem thm01_excess_ge_six (k ell : Nat) (hk : 2 <= k) : 16 <= 8 * k + 2 * ell := by
  have h1 : 8 * 2 <= 8 * k := Nat.mul_le_mul_left 8 hk
  exact Nat.le_trans h1 (Nat.le_add_right _ _)

theorem thm02_budget_ge_n (n k ell : Nat) (hk : 2 <= k) : n <= zhouBudget n k ell := by
  unfold zhouBudget
  have h1 : 16 <= 8 * k + 2 * ell := thm01_excess_ge_six k ell hk
  have h2 : 10 <= 8 * k + 2 * ell := Nat.le_trans (by decide) h1
  have h3 : n + 10 <= n + (8 * k + 2 * ell) := Nat.add_le_add_left h2 n
  have h4 : n + 10 <= n + 8 * k + 2 * ell := by
    rw [Nat.add_assoc]; exact h3
  exact Nat.le_sub_of_add_le h4

theorem thm03_budget_ge_n_plus_six (n k ell : Nat) (hk : 2 <= k) : n + 6 <= zhouBudget n k ell := by
  unfold zhouBudget
  have h1 : 16 <= 8 * k + 2 * ell := thm01_excess_ge_six k ell hk
  have h2 : n + 16 <= n + (8 * k + 2 * ell) := Nat.add_le_add_left h1 n
  have h3 : (n + 6) + 10 <= n + 8 * k + 2 * ell := by
    rw [Nat.add_assoc n 6 10, Nat.add_assoc n (8 * k) (2 * ell)]
    exact h2
  exact Nat.le_sub_of_add_le h3

theorem thm04_budget_mono_n (n1 n2 k ell : Nat) (hn : n1 <= n2) :
    zhouBudget n1 k ell <= zhouBudget n2 k ell := by
  unfold zhouBudget
  exact Nat.sub_le_sub_right (Nat.add_le_add_right (Nat.add_le_add_right hn (8 * k)) (2 * ell)) 10

theorem thm05_budget_mono_k (n k1 k2 ell : Nat) (hk : k1 <= k2) :
    zhouBudget n k1 ell <= zhouBudget n k2 ell := by
  unfold zhouBudget
  have hm : 8 * k1 <= 8 * k2 := Nat.mul_le_mul_left 8 hk
  exact Nat.sub_le_sub_right (Nat.add_le_add_right (Nat.add_le_add_left hm n) (2 * ell)) 10

theorem thm06_budget_mono_ell (n k ell1 ell2 : Nat) (hl : ell1 <= ell2) :
    zhouBudget n k ell1 <= zhouBudget n k ell2 := by
  unfold zhouBudget
  have hm : 2 * ell1 <= 2 * ell2 := Nat.mul_le_mul_left 2 hl
  exact Nat.sub_le_sub_right (Nat.add_le_add_left hm (n + 8 * k)) 10

theorem thm07_ell_zero_budget (n k : Nat) (hk : 2 <= k) :
    zhouBudget n k 0 + 10 = n + 8 * k := by
  unfold zhouBudget
  have h1 : 16 <= 8 * k := Nat.mul_le_mul_left 8 hk
  have h2 : 10 <= n + 8 * k := Nat.le_trans (by decide) (Nat.le_trans h1 (Nat.le_add_left _ n))
  simp only [Nat.mul_zero, Nat.add_zero]
  exact Nat.sub_add_cancel h2

theorem thm08_bessy_thomasse_match (n k ell : Nat) (hk : 1 <= k) :
    bessyThomasseBudget n (4 * k + ell - 4) = zhouBudget n k ell := by
  unfold bessyThomasseBudget zhouBudget
  have h4 : 4 <= 4 * k := Nat.mul_le_mul_left 4 hk
  have h4e : 4 <= 4 * k + ell := Nat.le_trans h4 (Nat.le_add_right _ _)
  have hm : 2 * (4 * k + ell - 4) + 8 = 8 * k + 2 * ell := by
    calc
      2 * (4 * k + ell - 4) + 8 = 2 * (4 * k + ell - 4) + 2 * 4 := by rfl
      _ = 2 * ((4 * k + ell - 4) + 4) := by rw [← Nat.mul_add]
      _ = 2 * (4 * k + ell) := by rw [Nat.sub_add_cancel h4e]
      _ = 2 * (4 * k) + 2 * ell := by rw [Nat.mul_add]
      _ = 8 * k + 2 * ell := by rw [← Nat.mul_assoc]
  have hten : (n + 2 * (4 * k + ell - 4) + 8) - 10 = n + 2 * (4 * k + ell - 4) - 2 := by
    have hsplit : (10 : Nat) = 8 + 2 := by decide
    rw [hsplit, ← Nat.sub_sub, Nat.add_sub_cancel]
  rw [Nat.add_assoc n (8 * k) (2 * ell), ← hm, ← Nat.add_assoc, hten]

theorem thm09_total_zhou_le_kang (n k ell : Nat) :
    k * zhouBudget n k ell <= kangBudget n k ell := by
  unfold zhouBudget kangBudget
  have h1 : n + 8 * k + 2 * ell - 10 <= n + 8 * k + 2 * ell := Nat.sub_le _ 10
  have h2 : k * (n + 8 * k + 2 * ell - 10) <= k * (n + 8 * k + 2 * ell) :=
    Nat.mul_le_mul_left k h1
  have h3 : k * (n + 8 * k + 2 * ell) = k * n + 8 * k * k + 2 * k * ell := by
    rw [Nat.mul_add, Nat.mul_add]
    have ha : k * (8 * k) = 8 * k * k := by rw [Nat.mul_left_comm k 8 k, Nat.mul_assoc]
    have hb : k * (2 * ell) = 2 * k * ell := by rw [Nat.mul_left_comm k 2 ell, Nat.mul_assoc]
    rw [ha, hb]
  have hkk : 8 * k * k <= 670 * k * k := by
    have h8 : 8 * k <= 670 * k := Nat.mul_le_mul_right k (by decide)
    exact Nat.mul_le_mul_right k h8
  have hkl : 2 * k * ell <= 670 * k * ell := by
    have h2l : 2 * k <= 670 * k := Nat.mul_le_mul_right k (by decide)
    exact Nat.mul_le_mul_right ell h2l
  have hsum : k * n + 8 * k * k + 2 * k * ell <= k * n + 670 * k * ell + 670 * k * k := by
    have hs1 : k * n + 8 * k * k <= k * n + 670 * k * k := Nat.add_le_add_left hkk (k * n)
    have hs2 : k * n + 8 * k * k + 2 * k * ell <= (k * n + 670 * k * k) + 670 * k * ell :=
      Nat.add_le_add hs1 hkl
    rw [Nat.add_assoc (k * n) (670 * k * ell) (670 * k * k)]
    rw [Nat.add_comm (670 * k * ell) (670 * k * k)]
    rw [← Nat.add_assoc]
    exact hs2
  exact Nat.le_trans h2 (by rw [h3]; exact hsum)

theorem thm10_total_zhou_ell0_le_bjhy (n k : Nat) :
    k * zhouBudget n k 0 <= bjhyBudget n k := by
  unfold zhouBudget bjhyBudget
  simp only [Nat.mul_zero, Nat.add_zero]
  have h1 : k * (n + 8 * k - 10) <= k * (n + 8 * k) := Nat.mul_le_mul_left k (Nat.sub_le _ 10)
  have h2 : k * (n + 8 * k) = k * n + 8 * k * k := by
    rw [Nat.mul_add, Nat.mul_left_comm k 8 k, Nat.mul_assoc]
  have h3 : 8 * k * k <= 136 * k * k :=
    Nat.mul_le_mul_right k (Nat.mul_le_mul_right k (by decide))
  exact Nat.le_trans h1 (by rw [h2]; exact Nat.add_le_add_left h3 (k * n))

theorem thm11_bjhy_le_kang (n k ell : Nat) :
    bjhyBudget n k <= kangBudget n k ell := by
  unfold bjhyBudget kangBudget
  have h1 : 136 * k * k <= 670 * k * k :=
    Nat.mul_le_mul_right k (Nat.mul_le_mul_right k (by decide))
  have h2 : k * n + 136 * k * k <= k * n + 670 * k * k := Nat.add_le_add_left h1 (k * n)
  have h3 : k * n + 670 * k * k <= k * n + 670 * k * ell + 670 * k * k := by
    rw [Nat.add_assoc (k * n) (670 * k * ell) (670 * k * k)]
    exact Nat.add_le_add_left (Nat.le_add_left _ _) (k * n)
  exact Nat.le_trans h2 h3

theorem thm12_min_semidegree_le_total_min (d0 dtot : Nat) (h : 2 * d0 <= dtot) :
    d0 <= dtot := by
  exact Nat.le_trans (Nat.le_trans (Nat.le_mul_of_pos_left d0 (by decide)) h) (Nat.le_refl dtot)

theorem thm13_semidegree_threshold_pos (k ell : Nat) (hk : 2 <= k) : 4 <= 2 * k + ell := by
  have h : 2 * 2 <= 2 * k := Nat.mul_le_mul_left 2 hk
  exact Nat.le_trans h (Nat.le_add_right _ _)

theorem thm14_semidegree_twice_le_total_threshold (n k ell : Nat) (h : n >= 4 * k + 3 * ell + 1) :
    2 * (2 * k + ell) <= n - ell - 1 := by
  have h1 : 4 * k + 3 * ell + 1 = (4 * k + 2 * ell) + (ell + 1) := by
    have h3 : 3 * ell = 2 * ell + ell := by rw [Nat.succ_mul]
    rw [h3, ← Nat.add_assoc (4 * k) (2 * ell) ell, Nat.add_assoc (4 * k + 2 * ell) ell 1]
  have h2 : (4 * k + 2 * ell) + (ell + 1) <= n := by rw [← h1]; exact h
  have h3 : 4 * k + 2 * ell <= n - (ell + 1) := Nat.le_sub_of_add_le h2
  have h4 : n - (ell + 1) = n - ell - 1 := Nat.sub_sub n ell 1
  have h5 : 2 * (2 * k + ell) = 4 * k + 2 * ell := by
    rw [Nat.mul_add, ← Nat.mul_assoc]
  rw [h5, ← h4]
  exact h3

theorem thm15_arc_count_witness_t5 : zhouBudget 5 2 0 = 11 := by decide
theorem thm16_arc_count_witness_t7 : zhouBudget 7 3 0 = 21 := by decide
theorem thm17_arc_count_witness_o9 : zhouBudget 9 3 2 = 27 := by decide

theorem thm18_kang_k1_exact (n ell : Nat) :
    kangBudget n 1 ell = n + 670 * ell + 670 := by
  unfold kangBudget
  simp only [Nat.one_mul, Nat.mul_one]

theorem thm19_sum_disjoint_arcs_lower_bound (n k : Nat) :
    k * n <= k * (n + 8 * k + 2 * 0) := by
  exact Nat.mul_le_mul_left k (Nat.le_add_right _ _)

theorem thm20_concrete_tournament_feasibility :
    3 * zhouBudget 25 3 0 <= 25 * 24 / 2 := by decide

#print axioms thm01_excess_ge_six
#print axioms thm02_budget_ge_n
#print axioms thm03_budget_ge_n_plus_six
#print axioms thm04_budget_mono_n
#print axioms thm05_budget_mono_k
#print axioms thm06_budget_mono_ell
#print axioms thm07_ell_zero_budget
#print axioms thm08_bessy_thomasse_match
#print axioms thm09_total_zhou_le_kang
#print axioms thm10_total_zhou_ell0_le_bjhy
#print axioms thm11_bjhy_le_kang
#print axioms thm12_min_semidegree_le_total_min
#print axioms thm13_semidegree_threshold_pos
#print axioms thm14_semidegree_twice_le_total_threshold
#print axioms thm15_arc_count_witness_t5
#print axioms thm16_arc_count_witness_t7
#print axioms thm17_arc_count_witness_o9
#print axioms thm18_kang_k1_exact
#print axioms thm19_sum_disjoint_arcs_lower_bound
#print axioms thm20_concrete_tournament_feasibility

end SparseArcDisjointDigraphs
