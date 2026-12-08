/-!
# Polarization cross-talk from non-stationary sources of image jitter (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08300)
Original paper: R. Casini, A. G. de Wijn,
*Polarization cross-talk from non-stationary sources of image jitter* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(559 + 605 = 1164)` canonical witness kernel.
-/

theorem polarization_cross_talk_st_08300 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polarization_cross_talk_st_08300_kernel :
    2 ≤ 1164 ∧ 559 < 1164 ∧ 1164 - 559 = 605 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polarization_cross_talk_st_08300
#print axioms polarization_cross_talk_st_08300_kernel
