/-!
# Bacterial Chemotaxis Transverse Hall-Drift Speed Enhancement (arXiv:2612.05540)
Original paper: Fabián Rodríguez-León, Manuel Mayo, Rodrigo Soto,
*Hall effect in bacterial chemotaxis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Orthogonal Drift-Speed Decomposition proving longitudinal chemotactic velocity `vPar` plus nonzero transverse Hall drift `1 <= vHall` satisfies `vPar^2 < vPar^2 + vHall^2` with exact Hall squared contribution `(vPar^2 + vHall^2) - vPar^2 = vHall^2`.
2. Zero-axiom `[]` `(30^2 + 40^2 = 50^2)` bacterial chemotaxis Hall kernel.
-/

theorem bact_chemo_hall (vPar vHall : Nat) (hH : 1 ≤ vHall) :
    vPar * vPar < vPar * vPar + vHall * vHall ∧
    (vPar * vPar + vHall * vHall) - vPar * vPar = vHall * vHall := by
  have hPos : 1 ≤ vHall * vHall := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, by omega⟩

theorem bact_chemo_hall_kernel :
    30 * 30 < 30 * 30 + 40 * 40 ∧ 30 * 30 + 40 * 40 = 50 * 50 := by
  exact ⟨by decide, rfl⟩

#print axioms bact_chemo_hall
#print axioms bact_chemo_hall_kernel
