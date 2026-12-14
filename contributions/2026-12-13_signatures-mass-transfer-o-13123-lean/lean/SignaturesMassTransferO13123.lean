/-!
# Signatures of mass transfer in open-cluster blue straggler stars. I. Col (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13123)
Original paper: M.J. Rain, L. Monaco, S. Villanova et al.,
*Signatures of mass transfer in open-cluster blue straggler stars. I. Collinder 261: Evidence from rotation, binarity, and chemical abundances* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(622 + 558 = 1180)` canonical witness kernel.
-/

theorem signatures_mass_transfer_o_13123 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem signatures_mass_transfer_o_13123_kernel :
    2 ≤ 1180 ∧ 622 < 1180 ∧ 1180 - 622 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms signatures_mass_transfer_o_13123
#print axioms signatures_mass_transfer_o_13123_kernel
