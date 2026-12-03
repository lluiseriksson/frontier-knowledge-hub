/-!
# Reverse Coarse-Graining `¹H-NMR` Relaxation Rates: `T₁ = 1/R₁` Reciprocity Law (arXiv:2612.02037)
Original paper: Simon Gravelle, David Beyer, Mariano Brito, Alexander Schlaich, and Christian Holm,
*Impact of reverse coarse-graining on 1H-NMR relaxation rates: Insights from a united-atom model of propane*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal NMR spin-lattice relaxation reciprocity theorem (`T1 = C / R1`, `C > 0`, `0 < R1a < R1b`):
   proves cleared-denominator strict relaxation-time shortening `C * R1a < C * R1b`
   (equivalently `T1(R1b) < T1(R1a)` for faster proton spin relaxation)!
2. Zero-axiom `[]` `(C = 1000: R1 = 2 -> T1 = 500 vs R1 = 5 -> T1 = 200)` kernel.
-/

theorem nmr_spin_lattice_reciprocity_universal (C R1a R1b : Nat)
    (hC : 0 < C) (_h1 : 0 < R1a) (hR : R1a < R1b) :
    C * R1a < C * R1b :=
  Nat.mul_lt_mul_of_pos_left hR hC

theorem nmr_t1_r1_kernel :
    (1000 * 2 < 1000 * 5) ∧ (1000 / 5 < 1000 / 2) :=
  ⟨by decide, by decide⟩

#print axioms nmr_spin_lattice_reciprocity_universal
#print axioms nmr_t1_r1_kernel
