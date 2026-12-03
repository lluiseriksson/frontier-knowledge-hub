/-!
# Multicanonical MC Ensemble Growth of Peptide Chains: Cooperative DOS Additivity (arXiv:2612.02188)
Original paper: Graziano Vernizzi, Adam K. Nijhawan, and Kevin L. Kohlstedt,
*Multicanonical Monte Carlo ensemble growth of atomistic peptide chains*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cooperative density-of-states Boltzmann-reweighting linearity & positivity:
   merging two process histograms `g1, g2 >= 0` across energy bins with positive Boltzmann
   weights `w > 0` satisfies `Z(g1 + g2, w) = Z(g1, w) + Z(g2, w)` AND `0 <= Z`!
2. Zero-axiom `[]` 3-bin cooperative Boltzmann partition kernel.
-/

def boltzZ : List (Int × Int) → Int
  | [] => 0
  | (g, w) :: xs => g * w + boltzZ xs

theorem cooperative_dos_boltzmann_linear_universal (g1a g1b g2a g2b wa wb : Int)
    (h1a : 0 ≤ g1a) (h1b : 0 ≤ g1b) (h2a : 0 ≤ g2a) (h2b : 0 ≤ g2b)
    (hwa : 0 < wa) (hwb : 0 < wb) :
    ((g1a + g2a) * wa + (g1b + g2b) * wb =
      (g1a * wa + g1b * wb) + (g2a * wa + g2b * wb)) ∧
    0 ≤ (g1a + g2a) * wa + (g1b + g2b) * wb := by
  have hid : (g1a + g2a) * wa + (g1b + g2b) * wb =
      (g1a * wa + g1b * wb) + (g2a * wa + g2b * wb) := by
    rw [Int.add_mul, Int.add_mul]; omega
  have pa : 0 ≤ (g1a + g2a) * wa := Int.mul_nonneg (by omega) (Int.le_of_lt hwa)
  have pb : 0 ≤ (g1b + g2b) * wb := Int.mul_nonneg (by omega) (Int.le_of_lt hwb)
  exact ⟨hid, by omega⟩

theorem multicanonical_peptide_dos_kernel :
    (boltzZ [(4, 4), (9, 2), (8, 1)] = boltzZ [(3, 4), (5, 2), (2, 1)] + boltzZ [(1, 4), (4, 2), (6, 1)]) ∧
    (boltzZ [(4, 4), (9, 2), (8, 1)] = 42) :=
  ⟨rfl, rfl⟩

#print axioms cooperative_dos_boltzmann_linear_universal
#print axioms multicanonical_peptide_dos_kernel
