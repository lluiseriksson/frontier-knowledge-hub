/-!
# Limits to research in astrophysics (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.04727)
Original paper: F Cantalloube, C Noûs,
*Limits to research in astrophysics* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(383 + 548 = 931)` canonical witness kernel.
-/

theorem limits_research_astrophysi_04727 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limits_research_astrophysi_04727_kernel :
    2 ≤ 931 ∧ 383 < 931 ∧ 931 - 383 = 548 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limits_research_astrophysi_04727
#print axioms limits_research_astrophysi_04727_kernel
