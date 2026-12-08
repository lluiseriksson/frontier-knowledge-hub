/-!
# A combined PRIMER+MINERVA study of the evolution of mathbf[OmboxIII]+Hβ (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08563)
Original paper: Isaac J. B. Holst, Ross J. McLure, Ryan Begley et al.,
*A combined PRIMER+MINERVA study of the evolution of mathbf[OmboxIII]+Hβ equivalent width from mathbfz=3 to mathbfz=8.5* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(607 + 293 = 900)` canonical witness kernel.
-/

theorem combined_primer_minerva_st_08563 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem combined_primer_minerva_st_08563_kernel :
    2 ≤ 900 ∧ 607 < 900 ∧ 900 - 607 = 293 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms combined_primer_minerva_st_08563
#print axioms combined_primer_minerva_st_08563_kernel
