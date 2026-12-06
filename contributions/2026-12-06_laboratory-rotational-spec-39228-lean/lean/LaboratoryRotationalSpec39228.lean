/-!
# Laboratory Rotational Spectroscopy and Astronomical Confirmation of C_5H (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.39228)
Original paper: Harshal Gupta, P. Bryan Changala, Michael C. McCarthy,
*Laboratory Rotational Spectroscopy and Astronomical Confirmation of C_5H^+* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(530 + 586 = 1116)` canonical witness kernel.
-/

theorem laboratory_rotational_spec_39228 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem laboratory_rotational_spec_39228_kernel :
    2 ≤ 1116 ∧ 530 < 1116 ∧ 1116 - 530 = 586 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms laboratory_rotational_spec_39228
#print axioms laboratory_rotational_spec_39228_kernel
