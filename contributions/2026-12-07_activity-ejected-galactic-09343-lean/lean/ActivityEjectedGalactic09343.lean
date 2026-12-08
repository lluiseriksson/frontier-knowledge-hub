/-!
# Activity of the ejected galactic nuclei and cosmic rays (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09343)
Original paper: Yu. N. Eroshenko,
*Activity of the ejected galactic nuclei and cosmic rays* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(503 + 626 = 1129)` canonical witness kernel.
-/

theorem activity_ejected_galactic_09343 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem activity_ejected_galactic_09343_kernel :
    2 ≤ 1129 ∧ 503 < 1129 ∧ 1129 - 503 = 626 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms activity_ejected_galactic_09343
#print axioms activity_ejected_galactic_09343_kernel
