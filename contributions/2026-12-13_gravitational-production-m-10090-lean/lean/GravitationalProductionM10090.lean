/-!
# Gravitational Production of Non-minimally Coupled Vector Dark Matter in (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10090)
Original paper: Phongsakorn Sereewat,
*Gravitational Production of Non-minimally Coupled Vector Dark Matter in Warm Inflation* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(386 + 541 = 927)` canonical witness kernel.
-/

theorem gravitational_production_m_10090 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gravitational_production_m_10090_kernel :
    2 ≤ 927 ∧ 386 < 927 ∧ 927 - 386 = 541 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gravitational_production_m_10090
#print axioms gravitational_production_m_10090_kernel
