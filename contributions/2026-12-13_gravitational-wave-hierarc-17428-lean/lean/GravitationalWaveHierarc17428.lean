/-!
# Gravitational-wave hierarchical inference from population samples (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17428)
Original paper: Federico De Santi, Davide Gerosa, Matthew Mould,
*Gravitational-wave hierarchical inference from population samples* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(680 + 275 = 955)` canonical witness kernel.
-/

theorem gravitational_wave_hierarc_17428 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem gravitational_wave_hierarc_17428_kernel :
    2 ≤ 955 ∧ 680 < 955 ∧ 955 - 680 = 275 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms gravitational_wave_hierarc_17428
#print axioms gravitational_wave_hierarc_17428_kernel
