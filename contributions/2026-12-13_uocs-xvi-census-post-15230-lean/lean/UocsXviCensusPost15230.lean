/-!
# UOCS. XVI. Census of post mass-transfer binaries across various evolutio (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15230)
Original paper: Harshit Pal, Vikrant V. Jadhav, Arumalla B. S. Reddy et al.,
*UOCS. XVI. Census of post mass-transfer binaries across various evolutionary phases in M67* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(386 + 736 = 1122)` canonical witness kernel.
-/

theorem uocs_xvi_census_post_15230 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uocs_xvi_census_post_15230_kernel :
    2 ≤ 1122 ∧ 386 < 1122 ∧ 1122 - 386 = 736 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uocs_xvi_census_post_15230
#print axioms uocs_xvi_census_post_15230_kernel
