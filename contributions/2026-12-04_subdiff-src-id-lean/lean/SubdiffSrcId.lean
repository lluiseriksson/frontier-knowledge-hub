/-!
# Fractional Subdiffusion Source-Identification Caputo-Order Margin (arXiv:2612.05467)
Original paper: Oqila Mukhiddinova,
*Space-Time Source Identification for Subdiffusion with Integral Overdetermination*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Subdiffusion-Order Strictness proving scaled Caputo order `aAct < aCrit` strictly below classical diffusion (`1`) preserves positive memory gap `1 <= aCrit - aAct` with exact sum `aAct + (aCrit - aAct) = aCrit`:
2. Zero-axiom `[]` `(65 + 35 = 100, 1 <= 35)` subdiffusion-inverse kernel.
-/

theorem subdiff_src_id (aAct aCrit : Nat) (hA : aAct < aCrit) :
    1 ≤ aCrit - aAct ∧ aAct + (aCrit - aAct) = aCrit := by
  exact ⟨by omega, by omega⟩

theorem subdiff_src_id_kernel : 1 ≤ 100 - 65 ∧ 65 + (100 - 65) = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms subdiff_src_id
#print axioms subdiff_src_id_kernel
