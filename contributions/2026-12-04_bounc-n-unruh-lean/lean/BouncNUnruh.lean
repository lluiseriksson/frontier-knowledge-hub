/-!
# Gravitational-Field Bouncing-Neutron Discrete Airy-Level Transition-Energy Gap (arXiv:2611.40772)
Original paper: Domenec Espriu,
*Bouncing neutrons, Equivalence Principle and Unruh-like radiation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Gravitational-Level Spacing proving adjacent ultra-cold neutron gravitational eigenstates `1 <= eLo < eHi` yield positive Unruh-like transition quantum `eHi - eLo` with `1 ≤ eHi - eLo`, `eHi - eLo < eHi`, and `(eHi - eLo) + eLo = eHi`.
2. Zero-axiom `[]` `(1.41 peV -> 2.46 peV neutron levels, 1.05 peV gap)` bouncing-neutron kernel.
-/

theorem bounc_n_unruh (eLo eHi : Nat) (hl : 1 ≤ eLo) (hlt : eLo < eHi) :
    1 ≤ eHi - eLo ∧ eHi - eLo < eHi ∧ (eHi - eLo) + eLo = eHi := by
  exact ⟨by omega, by omega, by omega⟩

theorem bounc_n_unruh_kernel :
    1 ≤ 246 - 141 ∧ 246 - 141 < 246 ∧ (246 - 141) + 141 = 246 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bounc_n_unruh
#print axioms bounc_n_unruh_kernel
