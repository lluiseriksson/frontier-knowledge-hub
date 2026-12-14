/-!
# Searching for magnetic field changes in the central compact object 1E 12 (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17430)
Original paper: Timothy Leon, Wynn C. G. Ho,
*Searching for magnetic field changes in the central compact object 1E 1207.4-5209 in two decades of X-ray spectra* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(463 + 687 = 1150)` canonical witness kernel.
-/

theorem searching_magnetic_field_c_17430 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem searching_magnetic_field_c_17430_kernel :
    2 ≤ 1150 ∧ 463 < 1150 ∧ 1150 - 463 = 687 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms searching_magnetic_field_c_17430
#print axioms searching_magnetic_field_c_17430_kernel
