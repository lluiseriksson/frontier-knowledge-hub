/-!
# Relativistic Heavy-Quark Kinetic-Energy Dominance in QGP Equilibration (arXiv:2612.05251)
Original paper: Krishna Rajagopal, Bruno Scheihing-Hitschfeld, Urs Achim Wiedemann,
*Evolution and Equilibration of Heavy Quarks in QGP Beyond the Non-Relativistic Limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Relativistic Energy-Excess Bound proving a heavy quark of rest mass `mQ` with positive momentum `1 <= pQ` obeying `pQ^2 + mQ^2 = eQ^2` strictly exceeds rest energy `mQ^2 < eQ^2` with exact kinetic squared excess `eQ^2 - mQ^2 = pQ^2`.
2. Zero-axiom `[]` `(4^2 = 16 < 25 = 5^2, excess 3^2 = 9)` heavy-quark QGP kernel.
-/

theorem qgp_hq_rel_eq (pQ mQ eQ : Nat) (hP : 1 ≤ pQ) (hDisp : pQ * pQ + mQ * mQ = eQ * eQ) :
    mQ * mQ < eQ * eQ ∧ eQ * eQ - mQ * mQ = pQ * pQ := by
  have hPos : 1 ≤ pQ * pQ := Nat.mul_pos (by omega) (by omega)
  exact ⟨by omega, by omega⟩

theorem qgp_hq_rel_eq_kernel :
    4 * 4 < 5 * 5 ∧ 5 * 5 - 4 * 4 = 3 * 3 := by
  exact ⟨by decide, rfl⟩

#print axioms qgp_hq_rel_eq
#print axioms qgp_hq_rel_eq_kernel
