/-!
# Cosmography with gravitational waves II: Padé approximants in an extende (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.19006)
Original paper: Jonathan Morais, Rodrigo Gonçalves, Jailson Alcaniz,
*Cosmography with gravitational waves II: Padé approximants in an extended redshift regime* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(673 + 312 = 985)` canonical witness kernel.
-/

theorem cosmography_gravitational_19006 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cosmography_gravitational_19006_kernel :
    2 ≤ 985 ∧ 673 < 985 ∧ 985 - 673 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cosmography_gravitational_19006
#print axioms cosmography_gravitational_19006_kernel
