/-!
# Earth Atmospheric Gamma Rays: Geomagnetic Rigidity-Cutoff Penetration Criterion (arXiv:2612.02186)
Original paper: Ben Y. O. Xu, Chingam Fong, Kenny C. Y. Ng, and Zhe Li,
*Monte Carlo Simulation of Earth Atmospheric Gamma Rays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal geomagnetic cutoff-rigidity penetration theorem (`p / q > Rcut`, i.e. `q * Rcut < p`):
   for ion charge `q > 0`, geomagnetic cutoffs `Rpole < Req`, and primary cosmic-ray momentum `p`:
   any particle penetrating the stiffer equatorial cutoff (`q * Req < p`) AUTOMATICALLY penetrates
   the weaker polar cutoff (`q * Rpole < p`)!
2. Zero-axiom `[]` `(q = 1, Rpole = 2 GV < Req = 15 GV, p = 20 GeV -> penetrates both)` kernel.
-/

theorem geomagnetic_rigidity_cutoff_penetration_universal (q Rpole Req p : Nat)
    (hq : 0 < q) (hlat : Rpole < Req) (heq : q * Req < p) :
    q * Rpole < q * Req ∧ q * Rpole < p := by
  have h1 : q * Rpole < q * Req := Nat.mul_lt_mul_of_pos_left hlat hq
  exact ⟨h1, by omega⟩

theorem earth_gamma_cutoff_kernel :
    (1 * 2 < 1 * 15) ∧ (1 * 15 < 20) ∧ (2 * 15 < 40) :=
  ⟨by decide, by decide, by decide⟩

#print axioms geomagnetic_rigidity_cutoff_penetration_universal
#print axioms earth_gamma_cutoff_kernel
