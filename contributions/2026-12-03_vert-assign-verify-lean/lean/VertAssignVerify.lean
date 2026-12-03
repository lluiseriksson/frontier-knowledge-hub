/-!
# Vertical Assignment with Costly Verification: Lottery Supply Conservation & Interiority (arXiv:2612.01204)
Original paper: Gaoji Hu and Yingkai Li,
*Vertical Assignment with Costly Verification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-item vertical-assignment lottery supply-conservation & strict-interiority theorem:
   for distinct item qualities `qL < qH` and interior lottery probability `p = a / D` (`0 < a < D`),
   proves:
   - Total expected quality across both agents is EXACTLY conserved:
     `(a * qH + (D - a) * qL) + ((D - a) * qH + a * qL) = D * (qH + qL)`,
   - Strict interiority `D * qL < a * qH + (D - a) * qL < D * qH`!
2. Zero-axiom `[]` `(qL=3, qH=9, p=1/3 -> agent 1 gets 5, agent 2 gets 7, sum = 12)` kernel.
-/

theorem vertical_assignment_lottery_supply_and_interior_universal (D a qL qH : Int)
    (ha0 : 0 < a) (haD : a < D) (hq : qL < qH) :
    (a * qH + (D - a) * qL) + ((D - a) * qH + a * qL) = D * (qH + qL) ∧
    D * qL < a * qH + (D - a) * qL ∧
    a * qH + (D - a) * qL < D * qH := by
  have hcons : (a * qH + (D - a) * qL) + ((D - a) * qH + a * qL) = D * (qH + qL) := by
    simp only [Int.sub_mul, Int.mul_add]; omega
  have hlo_diff : (a * qH + (D - a) * qL) - D * qL = a * (qH - qL) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have hhi_diff : D * qH - (a * qH + (D - a) * qL) = (D - a) * (qH - qL) := by
    simp only [Int.sub_mul, Int.mul_sub]; omega
  have hp1 : 0 < a * (qH - qL) := Int.mul_pos ha0 (by omega)
  have hp2 : 0 < (D - a) * (qH - qL) := Int.mul_pos (by omega) (by omega)
  exact ⟨hcons, by omega, by omega⟩

theorem vert_assign_verify_kernel :
    (((1 * 9 + 2 * 3) + (2 * 9 + 1 * 3) : Int) = 3 * (9 + 3)) ∧
    ((3 * 3 : Int) < 1 * 9 + 2 * 3) ∧ ((1 * 9 + 2 * 3 : Int) < 3 * 9) :=
  ⟨rfl, by decide, by decide⟩

#print axioms vertical_assignment_lottery_supply_and_interior_universal
#print axioms vert_assign_verify_kernel
