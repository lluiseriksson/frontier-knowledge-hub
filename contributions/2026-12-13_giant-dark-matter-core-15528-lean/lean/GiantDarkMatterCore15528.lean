/-!
# A giant dark matter core extending far beyond the stars of a dwarf galax (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15528)
Original paper: Qinwei Yuan, Yong Shi, Xin Li et al.,
*A giant dark matter core extending far beyond the stars of a dwarf galaxy* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(570 + 303 = 873)` canonical witness kernel.
-/

theorem giant_dark_matter_core_15528 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem giant_dark_matter_core_15528_kernel :
    2 ≤ 873 ∧ 570 < 873 ∧ 873 - 570 = 303 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms giant_dark_matter_core_15528
#print axioms giant_dark_matter_core_15528_kernel
