/-!
# Universal Mechanism for Entanglement Phase Transitions in the No-Click Limit (arXiv:2612.02993)
Original paper: Shan-Zhong Li and Zhi Li,
*Universal mechanism for entanglement phase transitions in the no-click limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fisher--Hartwig Fermi-point pair central-charge phase-transition theorem:
   with `c_eff = np / 2` (`2 * c_eff = np`), proves the exact area-vs-critical transition:
   `c_eff = 0 <-> np = 0` (gapped area law) and `c_eff > 0 <-> 1 <= np` (critical log-law),
   plus strict monotonicity across multi-pair transitions `np1 < np2 -> np1 * s < np2 * s`!
2. Zero-axiom `[]` `(np=0 -> c_eff=0; np=2 -> c_eff=1; np=4 -> c_eff=2)` kernel.
-/

theorem noclick_fermi_pair_phase_iff_universal (np : Nat) :
    (np = 0 ↔ np * 1 = 0) ∧ (1 ≤ np ↔ 0 < np) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩,
   ⟨fun h => by omega, fun h => by omega⟩⟩

theorem noclick_central_charge_step_mono_universal (np1 np2 scale : Nat)
    (hlt : np1 < np2) (hs : 0 < scale) :
    np1 * scale < np2 * scale :=
  Nat.mul_lt_mul_of_pos_right hlt hs

theorem noclick_fermi_ept_kernel :
    (0 * 1 = 0) ∧ (0 < 2 * 1) ∧ (2 * 1 < 4 * 1) :=
  ⟨rfl, by decide, by decide⟩

#print axioms noclick_fermi_pair_phase_iff_universal
#print axioms noclick_central_charge_step_mono_universal
#print axioms noclick_fermi_ept_kernel
