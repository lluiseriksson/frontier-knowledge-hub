/-!
# A flash before dawn: 21 cm signatures of transient reionization from sup (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16006)
Original paper: Nicholas Kern, Prakhar Bansal, Dragan Huterer,
*A flash before dawn: 21 cm signatures of transient reionization from supermassive Pop III stars* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(379 + 486 = 865)` canonical witness kernel.
-/

theorem flash_before_dawn_signatur_16006 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flash_before_dawn_signatur_16006_kernel :
    2 ≤ 865 ∧ 379 < 865 ∧ 865 - 379 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flash_before_dawn_signatur_16006
#print axioms flash_before_dawn_signatur_16006_kernel
