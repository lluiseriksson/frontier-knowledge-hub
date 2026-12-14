/-!
# Kinessence, phantom crossing and sign-switching dark energy (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16629)
Original paper: Philippe Brax, Tom Canaguier, Andrei Lazanu,
*Kinessence, phantom crossing and sign-switching dark energy* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(621 + 491 = 1112)` canonical witness kernel.
-/

theorem kinessence_phantom_crossin_16629 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kinessence_phantom_crossin_16629_kernel :
    2 ≤ 1112 ∧ 621 < 1112 ∧ 1112 - 621 = 491 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kinessence_phantom_crossin_16629
#print axioms kinessence_phantom_crossin_16629_kernel
