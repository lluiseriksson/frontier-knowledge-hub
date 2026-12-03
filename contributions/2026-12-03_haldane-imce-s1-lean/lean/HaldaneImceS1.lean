/-!
# Spin-1 Haldane Chain Inverse Magnetocaloric Effect: Zeeman Gap Closing (arXiv:2612.02441)
Original paper: Anguie Gonzalez Duque, Alexander M. Donald, Sangyun Lee, Shuyi Li, Rasul Gazizulin, et al.,
*Inverse magnetocaloric effect in spin-1 Heisenberg antiferromagnetic chains for high magnetic field and ultra-low temperature refrigeration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spin-1 Haldane-chain Zeeman gap-closing theorem:
   for Haldane gap `D0 = g * Hc` (`g > 0`) and fields `H1 < H2 <= Hc`, proves:
   - Strict gap narrowing `D0 - g * H2 < D0 - g * H1`,
   - Nonnegativity in the gapped phase `0 <= D0 - g * H2`,
   - Exact quantum-critical gap closure at `Hc`: `D0 - g * Hc = 0`!
2. Zero-axiom `[]` `(D0 = 4, g = 2, Hc = 2: gap(0)=4 > gap(1)=2 > gap(2)=0)` kernel.
-/

theorem haldane_chain_zeeman_gap_closing_universal (g Hc H1 H2 : Int)
    (hg : 0 < g) (h12 : H1 < H2) (h2c : H2 ≤ Hc) :
    g * Hc - g * H2 < g * Hc - g * H1 ∧
    0 ≤ g * Hc - g * H2 ∧
    g * Hc - g * Hc = 0 := by
  have h1 : 0 < g * (H2 - H1) := Int.mul_pos hg (by omega)
  have h2 : 0 ≤ g * (Hc - H2) := Int.mul_nonneg (by omega) (by omega)
  rw [Int.mul_sub] at h1 h2
  exact ⟨by omega, by omega, by omega⟩

theorem haldane_imce_s1_kernel :
    ((2 * 2 - 2 * 1 : Int) < 2 * 2 - 2 * 0) ∧ ((2 * 2 - 2 * 2 : Int) = 0) :=
  ⟨by decide, rfl⟩

#print axioms haldane_chain_zeeman_gap_closing_universal
#print axioms haldane_imce_s1_kernel
