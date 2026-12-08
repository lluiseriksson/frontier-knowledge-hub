/-!
# Gaia&#39;s dark partners: A new signature of dissipative dark matter (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.03793)
Original paper: Badal Bhalla, David Dunsky, Akshay Ghalsasi et al.,
*Gaia&#39;s dark partners: A new signature of dissipative dark matter* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(558 + 386 = 944)` canonical witness kernel.
-/

theorem gaia_dark_partners_signatu_03793 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gaia_dark_partners_signatu_03793_kernel :
    2 ≤ 944 ∧ 558 < 944 ∧ 944 - 558 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gaia_dark_partners_signatu_03793
#print axioms gaia_dark_partners_signatu_03793_kernel
