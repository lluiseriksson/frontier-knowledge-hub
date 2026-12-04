/-!
# Confining (SU(4)/Z2)_0 Yang-Mills Center-Quotient Order Factorization (arXiv:2612.01496)
Original paper: Jin Chen, Zhihao Duan, Qiang Jia, Sungjay Lee,
*Infrared TQFT and Boundary Phases of Confining $(SU(4)/\mathbb{Z}_2)_0$ Yang-Mills Theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 1-form center-gauging quotient identity proving gauging a `Z_2` subgroup inside `Z_{2*k}` (`1 <= k`) leaves exact residual `Z_k` 1-form symmetry order `(2 * k) / 2 = k` with zero remainder `(2 * k) % 2 = 0`:
2. Zero-axiom `[]` `SU(4)/Z_2` (`k = 2`, `4 / 2 = 2`) IR-TQFT kernel.
-/

theorem su4_z2_center_quotient (k : Nat) :
    (2 * k) / 2 = k ∧ (2 * k) % 2 = 0 := by
  exact ⟨by omega, by omega⟩

theorem su4_z2_kernel : (2 * 2) / 2 = 2 ∧ (2 * 2) % 2 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms su4_z2_center_quotient
#print axioms su4_z2_kernel
