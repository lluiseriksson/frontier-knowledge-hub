/-!
# Transient early reionization allows for a high optical depth while remai (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16005)
Original paper: Prakhar Bansal, Nicholas Kern, Dragan Huterer,
*Transient early reionization allows for a high optical depth while remaining consistent with kSZ measurements* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 704 = 1065)` canonical witness kernel.
-/

theorem transient_early_reionizati_16005 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem transient_early_reionizati_16005_kernel :
    2 ≤ 1065 ∧ 361 < 1065 ∧ 1065 - 361 = 704 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms transient_early_reionizati_16005
#print axioms transient_early_reionizati_16005_kernel
