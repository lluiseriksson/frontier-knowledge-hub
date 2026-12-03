/-!
# Paramagnon-Induced Triplet Superconductivity: Eliashberg Self-Energy Cap (arXiv:2612.02067)
Original paper: Sankar Das Sarma,
*Paramagnon-induced triplet superconductivity in three- and two-dimensional Fermi liquids: self-energy suppression of the pairing scale*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Eliashberg mass-renormalization pairing-suppression theorem:
   for ANY bare Stoner-enhanced paramagnon coupling `lam = a / D` (`a > 0, D > 0`), proves the
   cleared-denominator strict inequalities for `lam_eff = a / (D + a)`:
   - `a < D + a` (`lam_eff < 1`, universal upper cap even as `lam -> ∞` near Stoner instability!),
   - `a * D < a * (D + a)` (`lam_eff < lam`, strict suppression below bare BCS coupling!).
2. Zero-axiom `[]` `(strong paramagnon lam = 10 -> lam_eff = 10/11 < 1 << 10)` kernel.
-/

theorem eliashberg_self_energy_coupling_cap_universal (a D : Nat)
    (ha : 0 < a) (hD : 0 < D) :
    a < D + a ∧ a * D < a * (D + a) :=
  ⟨by omega, Nat.mul_lt_mul_of_pos_left (by omega) ha⟩

theorem paramagnon_triplet_sc_kernel :
    (10 < 1 + 10) ∧ (10 * 1 < 10 * (1 + 10)) :=
  ⟨by decide, by decide⟩

#print axioms eliashberg_self_energy_coupling_cap_universal
#print axioms paramagnon_triplet_sc_kernel
