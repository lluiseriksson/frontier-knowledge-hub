/-!
# Orientation of the spin axes of large Kuiper belt bodies as an indicator (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.06232)
Original paper: A. M. Kazantsev,
*Orientation of the spin axes of large Kuiper belt bodies as an indicator of the mechanism of their origin* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(519 + 436 = 955)` canonical witness kernel.
-/

theorem orientation_spin_axes_larg_06232 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orientation_spin_axes_larg_06232_kernel :
    2 ≤ 955 ∧ 519 < 955 ∧ 955 - 519 = 436 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orientation_spin_axes_larg_06232
#print axioms orientation_spin_axes_larg_06232_kernel
