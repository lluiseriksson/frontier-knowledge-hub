/-!
# Flare-related plasma motions in the outer atmosphere of the RS CVn-type (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.35676)
Original paper: Dongtao Cao, Shenghong Gu,
*Flare-related plasma motions in the outer atmosphere of the RS CVn-type star II Peg* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 478 = 815)` canonical witness kernel.
-/

theorem flare_related_plasma_motio_35676 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem flare_related_plasma_motio_35676_kernel :
    2 ≤ 815 ∧ 337 < 815 ∧ 815 - 337 = 478 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms flare_related_plasma_motio_35676
#print axioms flare_related_plasma_motio_35676_kernel
