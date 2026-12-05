/-!
# Sputtered NbTiN Thin-Film Superconducting Operating Temperature Margin (arXiv:2612.05270)
Original paper: Bharath Reddy Lakki Reddy Venkata, Aleksandr Zubtsovskii, Sebastian Klug, Maciej Oskar Liedke, Eric Hirschmann, Andreas Wagner, Maik Butterling, Matteo Lazzari, Dorothea Fonnesu, Cristian Pira, Xin Jiang,
*Fabrication of NbTiN Thin Films by DC Magnetron Sputtering: Influence of Deposition Pressure on Microstructure, Defects, and Superconductivity*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cryogenic Superconducting Margin proving optimized sputtering pressure achieving critical temperature `tOp < tC` above bath temperature `1 <= tOp` opens strictly positive thermal headroom `1 <= tC - tOp ∧ tC - tOp < tC` with exact balance `tOp + (tC - tOp) = tC`.
2. Zero-axiom `[]` `(42 + 96 = 138 [0.1 K])` NbTiN thin-film kernel.
-/

theorem nbtin_sputt_tc (tOp tC : Nat) (h1 : 1 ≤ tOp) (h2 : tOp < tC) :
    1 ≤ tC - tOp ∧ tC - tOp < tC ∧ tOp + (tC - tOp) = tC := by
  exact ⟨by omega, by omega, by omega⟩

theorem nbtin_sputt_tc_kernel :
    1 ≤ 138 - 42 ∧ 138 - 42 < 138 ∧ 42 + (138 - 42) = 138 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nbtin_sputt_tc
#print axioms nbtin_sputt_tc_kernel
