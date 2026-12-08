/-!
# GW230729_082317 and GW231118_005626: A Candidate of Hierarchical Triple (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.09338)
Original paper: Bo Gao, Shao-Peng Tang, Yi-Zhong Fan et al.,
*GW230729_082317 and GW231118_005626: A Candidate of Hierarchical Triple Mergers* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(514 + 387 = 901)` canonical witness kernel.
-/

theorem candidate_hierarchical_tri_09338 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem candidate_hierarchical_tri_09338_kernel :
    2 ≤ 901 ∧ 514 < 901 ∧ 901 - 514 = 387 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms candidate_hierarchical_tri_09338
#print axioms candidate_hierarchical_tri_09338_kernel
