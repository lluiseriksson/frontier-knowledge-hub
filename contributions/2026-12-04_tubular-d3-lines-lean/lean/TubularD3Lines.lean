/-!
# Tubular D3-Brane Line-Operator Dirac-Zwanziger Pairing Antisymmetry (arXiv:2612.00885)
Original paper: Yosuke Imamura, Akihiro Sei, Xingchen Zou,
*Line operators for tubular D3-branes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dyonic line-operator antisymmetry proving the Dirac-Zwanziger symplectic pairing `<(e1, m1), (e2, m2)> = e1 * m2 - m1 * e2` is strictly antisymmetric (`(e1 * m2 - m1 * e2) + (e2 * m1 - m2 * e1) = 0`) and self-local (`e1 * m1 - m1 * e1 = 0`) on `Int`:
2. Zero-axiom `[]` `((3, 5), (7, 2) -> -29, +29)` tubular-D3 kernel.
-/

theorem tubular_d3_dirac_pairing (e1 m1 e2 m2 : Int) :
    (e1 * m2 - m1 * e2) + (e2 * m1 - m2 * e1) = 0 ∧ e1 * m1 - m1 * e1 = 0 := by
  rw [Int.mul_comm e2 m1, Int.mul_comm m2 e1, Int.mul_comm m1 e1]
  exact ⟨by omega, by omega⟩

theorem tubular_d3_kernel : ((3 : Int) * 2 - 5 * 7) + (7 * 5 - 2 * 3) = 0 := by
  rfl

#print axioms tubular_d3_dirac_pairing
#print axioms tubular_d3_kernel
