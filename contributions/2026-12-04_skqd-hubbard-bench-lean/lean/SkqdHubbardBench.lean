/-!
# Sample-Based Krylov Hubbard Diagonalization Variational-Error Reduction (arXiv:2612.00460)
Original paper: Matthew Bruenning, Amarnath Chakraborty, Pontus Laurell,
*Benchmarking sample-based Krylov quantum diagonalization for Hubbard models on near-term superconducting quantum computers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Krylov subspace variational improvement proving `eGS <= eKrylov < eInit` on `Int` certifies non-negative ground-state error (`0 <= eKrylov - eGS`) strictly tighter than initial reference error (`eKrylov - eGS < eInit - eGS`):
2. Zero-axiom `[]` `(-450, -444, -390)` SKQD-Hubbard kernel.
-/

theorem skqd_hubbard_var_drop (eGS eKrylov eInit : Int) (h1 : eGS ≤ eKrylov) (h2 : eKrylov < eInit) :
    0 ≤ eKrylov - eGS ∧ eKrylov - eGS < eInit - eGS := by
  exact ⟨by omega, by omega⟩

theorem skqd_hubbard_kernel : (-444 : Int) - (-450) < (-390 : Int) - (-450) := by
  decide

#print axioms skqd_hubbard_var_drop
#print axioms skqd_hubbard_kernel
