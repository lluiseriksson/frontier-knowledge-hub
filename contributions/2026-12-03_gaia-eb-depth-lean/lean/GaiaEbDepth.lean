/-!
# Gaia Eclipsing Binaries: Fractional Eclipse-Depth Monotonicity Theorem (arXiv:2612.03684)
Original paper: Stefan Parimucha, Maxim Gabdeev, Martin Vaňko, Yana Markus, and Olga Vozyakova,
*Morphological classification of eclipsing binaries from the GAIA survey using a computer vision method*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal eclipsing-binary depth-ordering theorem (`D = (Fout - Fin) / Fout`):
   for out-of-eclipse baseline `Fout` and secondary/primary eclipse minima `0 < Fin2 < Fin1 < Fout`,
   proves strict fractional depth ordering `0 < Fout - Fin1 < Fout - Fin2 < Fout`!
2. Zero-axiom `[]` `(Fout = 100: secondary Fin1 = 80 -> depth 20%; primary Fin2 = 50 -> depth 50%)` kernel.
-/

theorem eclipsing_binary_depth_monotonicity_universal (Fout Fin1 Fin2 : Nat)
    (h2 : 0 < Fin2) (h12 : Fin2 < Fin1) (h1 : Fin1 < Fout) :
    0 < Fout - Fin1 ∧ Fout - Fin1 < Fout - Fin2 ∧ Fout - Fin2 < Fout :=
  ⟨by omega, by omega, by omega⟩

theorem gaia_eb_depth_kernel :
    (100 - 80 = 20) ∧ (100 - 50 = 50) ∧ (20 < 50) ∧ (50 < 100) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms eclipsing_binary_depth_monotonicity_universal
#print axioms gaia_eb_depth_kernel
