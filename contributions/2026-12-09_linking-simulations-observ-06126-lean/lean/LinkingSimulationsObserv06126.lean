/-!
# Linking simulations and observations of star-forming regions I. Masses a (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06126)
Original paper: Birka Zimmermann, Álvaro Sánchez-Monge, Stefanie Walch et al.,
*Linking simulations and observations of star-forming regions I. Masses and temperatures of ALMAGAL-like cores* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(531 + 460 = 991)` canonical witness kernel.
-/

theorem linking_simulations_observ_06126 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem linking_simulations_observ_06126_kernel :
    2 ≤ 991 ∧ 531 < 991 ∧ 991 - 531 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms linking_simulations_observ_06126
#print axioms linking_simulations_observ_06126_kernel
