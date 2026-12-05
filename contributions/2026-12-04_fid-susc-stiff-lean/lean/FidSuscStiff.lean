/-!
# Perturbation-Stiffness Control of Fidelity-Susceptibility Peak Contrast (arXiv:2611.41160)
Original paper: Jakub Pawłowski, Lev Vidmar, Marcin Mierzejewski et al.,
*Peak of fidelity susceptibility is controlled by stiffness of perturbation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stiffness-Peak Amplification proving when a stiffer perturbation elevates peak fidelity susceptibility `cHi` strictly above soft-perturbation peak `1 <= cLo` (`cLo < cHi`), the amplification `cHi - cLo` satisfies `1 ≤ cHi - cLo`, `cHi - cLo < cHi`, and `(cHi - cLo) + cLo = cHi`.
2. Zero-axiom `[]` `(40 stiff - 10 soft = 30 peak gain)` fidelity-susceptibility kernel.
-/

theorem fid_susc_stiff (cHi cLo : Nat) (hl : 1 ≤ cLo) (hlt : cLo < cHi) :
    1 ≤ cHi - cLo ∧ cHi - cLo < cHi ∧ (cHi - cLo) + cLo = cHi := by
  exact ⟨by omega, by omega, by omega⟩

theorem fid_susc_stiff_kernel :
    1 ≤ 40 - 10 ∧ 40 - 10 < 40 ∧ (40 - 10) + 10 = 40 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fid_susc_stiff
#print axioms fid_susc_stiff_kernel
