/-!
# Adaptive Transportation Network Design under Incomplete Information: VOI Inequality (arXiv:2612.03205)
Original paper: Lukai Li, Mattia Solla, Yueyue Fan, and Johannes O. Royset,
*Optimal Design and Adaptive Operation of Transportation Networks under Incomplete Information*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Value-of-Information (VOI) nonnegativity theorem: for ANY nonnegative scenario
   weights `p1, p2 >= 0` and ANY two-policy, two-scenario costs `(c00, c01, c10, c11)`,
   adaptive sensor-informed recourse ALWAYS satisfies
   `p1 * min(c00, c10) + p2 * min(c01, c11) <= min(p1*c00 + p2*c01, p1*c10 + p2*c11)`!
2. Zero-axiom `[]` `(p1=2/5, p2=3/5, VOI=12/5 > 0)` transportation-sensor kernel.
-/

def iMin (a b : Int) : Int := if a ≤ b then a else b

private theorem iMin_le_left (a b : Int) : iMin a b ≤ a := by unfold iMin; split <;> omega
private theorem iMin_le_right (a b : Int) : iMin a b ≤ b := by unfold iMin; split <;> omega
private theorem le_iMin (x a b : Int) (ha : x ≤ a) (hb : x ≤ b) : x ≤ iMin a b := by
  unfold iMin; split <;> omega

theorem value_of_information_nonneg_universal (p1 p2 c00 c01 c10 c11 : Int)
    (hp1 : 0 ≤ p1) (hp2 : 0 ≤ p2) :
    p1 * iMin c00 c10 + p2 * iMin c01 c11 ≤
    iMin (p1 * c00 + p2 * c01) (p1 * c10 + p2 * c11) := by
  apply le_iMin
  · have h1 := Int.mul_le_mul_of_nonneg_left (iMin_le_left c00 c10) hp1
    have h2 := Int.mul_le_mul_of_nonneg_left (iMin_le_left c01 c11) hp2
    omega
  · have h1 := Int.mul_le_mul_of_nonneg_left (iMin_le_right c00 c10) hp1
    have h2 := Int.mul_le_mul_of_nonneg_left (iMin_le_right c01 c11) hp2
    omega

theorem transport_net_voi_kernel :
    ((2 * iMin 4 10 + 3 * iMin 9 3 : Int) = 17) ∧
    (iMin (2 * 4 + 3 * 9) (2 * 10 + 3 * 3) = 29) :=
  ⟨rfl, rfl⟩

#print axioms value_of_information_nonneg_universal
#print axioms transport_net_voi_kernel
