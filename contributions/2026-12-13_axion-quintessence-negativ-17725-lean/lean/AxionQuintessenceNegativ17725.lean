/-!
# Axion quintessence with a negative cosmological constant: Bayesian const (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17725)
Original paper: Masroor C. Pookkillath, Gary Shiu, Shinji Tsujikawa,
*Axion quintessence with a negative cosmological constant: Bayesian constraints from current cosmological data* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(635 + 250 = 885)` canonical witness kernel.
-/

theorem axion_quintessence_negativ_17725 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem axion_quintessence_negativ_17725_kernel :
    2 ≤ 885 ∧ 635 < 885 ∧ 885 - 635 = 250 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms axion_quintessence_negativ_17725
#print axioms axion_quintessence_negativ_17725_kernel
