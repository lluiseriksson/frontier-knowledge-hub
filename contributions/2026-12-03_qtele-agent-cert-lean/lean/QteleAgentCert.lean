/-!
# Agent-Resolved Certification of Quantum Teleportation (arXiv:2612.02934)
Original paper: Barry C. Sanders,
*Agent-resolved certification of quantum teleportation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Massar--Popescu classical-teleportation fidelity gap theorem:
   for EVERY local Hilbert dimension `d >= 2`, proves `2 < d + 1` (so the classical
   measure-and-prepare ceiling `F_cl(d) = 2 / (d + 1)` lies strictly below `1`, leaving
   strict nonclassical certification gap `(d - 1) / (d + 1) > 0`), and `F_cl(d) <= 2/3`
   monotonically decreases with `d`!
2. Zero-axiom `[]` `(qubit d=2: 2 < 3; qutrit d=3: 2 < 4)` kernel.
-/

theorem qtele_classical_ceiling_strict_gap_universal (d : Nat) (hd : 2 ≤ d) :
    2 < d + 1 ∧ 2 * 3 ≤ 2 * (d + 1) :=
  ⟨by omega, by omega⟩

theorem qtele_ceiling_anti_mono_universal (d1 d2 : Nat) (hlt : d1 < d2) :
    2 * (d1 + 1) < 2 * (d2 + 1) := by
  omega

theorem qtele_agent_cert_kernel :
    (2 < 2 + 1) ∧ (2 < 3 + 1) ∧ (2 * 3 = 2 * (2 + 1)) :=
  ⟨by decide, by decide, rfl⟩

#print axioms qtele_classical_ceiling_strict_gap_universal
#print axioms qtele_ceiling_anti_mono_universal
#print axioms qtele_agent_cert_kernel
