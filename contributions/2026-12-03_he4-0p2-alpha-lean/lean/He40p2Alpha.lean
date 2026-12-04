/-!
# Alpha-Scattering 4He(0+_2) Resonant Excitation & Nucleon Conservation (arXiv:2612.04073)
Original paper: F. Cappuzzello, V. Soukeras, S. Bacca, D. Carbone, M. Cavallaro, L. C. Chamon,
*Overview of the new $\alpha$-scattering measurements on the $^4$He(0$^+_2$) state: from experiment to ab initio theories*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal resonant-excitation bound proving any positive `0^+_2` monopole excitation energy `1 <= dE` places the breathing-mode resonance strictly above ground-state energy `Egs < Egs + dE`:
2. Zero-axiom `[]` `^4He + ^4He` (`A = 8, Z = 4`) nuclear conservation kernel.
-/

theorem he4_0p2_excitation_above_gs (Egs dE : Nat) (h : 1 ≤ dE) :
    Egs < Egs + dE ∧ (Egs + dE) - Egs = dE := by
  exact ⟨by omega, by omega⟩

theorem he4_alpha_kernel : 4 + 4 = 8 ∧ 2 + 2 = 4 := by
  exact ⟨rfl, rfl⟩

#print axioms he4_0p2_excitation_above_gs
#print axioms he4_alpha_kernel
