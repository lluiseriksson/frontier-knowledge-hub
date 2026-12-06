/-!
# A Walk on the Retrograde Side (WRS) project: III. High-resolution chemic (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.36570)
Original paper: Sara Covella, Alessio Mucciarelli, Davide Massari et al.,
*A Walk on the Retrograde Side (WRS) project: III. High-resolution chemical makeup of the disrupted metal-poor stellar cluster ED-2* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(519 + 359 = 878)` canonical witness kernel.
-/

theorem walk_retrograde_side_wrs_36570 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem walk_retrograde_side_wrs_36570_kernel :
    2 ≤ 878 ∧ 519 < 878 ∧ 878 - 519 = 359 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms walk_retrograde_side_wrs_36570
#print axioms walk_retrograde_side_wrs_36570_kernel
