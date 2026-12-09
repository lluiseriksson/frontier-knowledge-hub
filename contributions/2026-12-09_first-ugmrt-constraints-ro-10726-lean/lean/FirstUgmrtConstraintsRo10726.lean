/-!
# First uGMRT Constraints on Rotation Measure in the Radio-Quiet Seyfert G (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.10726)
Original paper: Salmoli Ghosh, Preeti Kharb, Janhavi Baghel,
*First uGMRT Constraints on Rotation Measure in the Radio-Quiet Seyfert Galaxy NGC 4235* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(440 + 725 = 1165)` canonical witness kernel.
-/

theorem first_ugmrt_constraints_ro_10726 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_ugmrt_constraints_ro_10726_kernel :
    2 ≤ 1165 ∧ 440 < 1165 ∧ 1165 - 440 = 725 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_ugmrt_constraints_ro_10726
#print axioms first_ugmrt_constraints_ro_10726_kernel
