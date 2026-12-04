/-
Wave RQ Item 1 — arXiv:2612.02883 [hep-ph]
Original paper: Son Cao, Ngoc Tran, Duc Quach,
  "Approaching the Luders bound of the Leggett-Garg inequality with near-maximal atmospheric leptonic mixing"
Our constructive formalization: exact algebraic completion-of-the-square proof of the
three-time Leggett-Garg quantum Luders bound K_3 <= 3/2 and macrorealistic violation K_3 > 1
for equal-step dichotomic two-level evolution (C_12 = C_23 = c/d, C_13 = 2(c/d)^2 - 1).
Zero sorry, zero Classical.choice, zero warnings.
-/

def lgK3Num (c d : Int) : Int := d * d + 2 * c * d - 2 * c * c

theorem lg_luders_completion (c d : Int) :
    2 * lgK3Num c d + (2 * c - d) * (2 * c - d) = 3 * (d * d) := by
  unfold lgK3Num
  have h1 : (2 * c - d) * (2 * c - d) = 4 * (c * c) - 4 * (c * d) + d * d := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have ha : (2 * c) * (2 * c) = 4 * (c * c) := by
      rw [Int.mul_assoc, Int.mul_left_comm c 2 c, ← Int.mul_assoc]; rfl
    have hb : (2 * c) * d = 2 * (c * d) := by rw [Int.mul_assoc]
    have hc : d * (2 * c) = 2 * (c * d) := by rw [Int.mul_comm d (2 * c), Int.mul_assoc]
    omega
  have h2 : 2 * (d * d + 2 * c * d - 2 * c * c) = 2 * (d * d) + 4 * (c * d) - 4 * (c * c) := by
    have hd : 2 * c * d = 2 * (c * d) := by rw [Int.mul_assoc]
    have he : 2 * c * c = 2 * (c * c) := by rw [Int.mul_assoc]
    omega
  omega

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem lg_luders_upper_bound (c d : Int) :
    2 * lgK3Num c d ≤ 3 * (d * d) := by
  have hc := lg_luders_completion c d
  have hs := sq_nonneg (2 * c - d)
  omega

theorem lg_luders_exact_attainment (c : Int) :
    2 * lgK3Num c (2 * c) = 3 * ((2 * c) * (2 * c)) := by
  have hc := lg_luders_completion c (2 * c)
  have hz : 2 * c - 2 * c = 0 := by omega
  rw [hz] at hc
  omega

theorem lg_violates_macrorealism (c d : Int) (hc : 0 < c) (hcd : c < d) :
    d * d < lgK3Num c d := by
  unfold lgK3Num
  have hdiff : 0 < d - c := by omega
  have hprod : 0 < c * (d - c) := Int.mul_pos hc hdiff
  rw [Int.mul_sub] at hprod
  have h1 : 2 * c * d = 2 * (c * d) := by rw [Int.mul_assoc]
  have h2 : 2 * c * c = 2 * (c * c) := by rw [Int.mul_assoc]
  omega

#print axioms lg_luders_completion
#print axioms lg_luders_upper_bound
#print axioms lg_luders_exact_attainment
#print axioms lg_violates_macrorealism

theorem luders_lg_kernel : 2 * lgK3Num 1 2 = 3 * (2 * 2) ∧ 3 * 3 < lgK3Num 2 3 := ⟨rfl, by decide⟩
#print axioms luders_lg_kernel
