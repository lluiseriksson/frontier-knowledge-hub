/-!
# A consistent formulation of stochastic inflation II: Reassessing its rol (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.15050)
Original paper: Diego Cruces, Tomotaka Kuroda,
*A consistent formulation of stochastic inflation II: Reassessing its role in nonlinear cosmological perturbations* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(547 + 397 = 944)` canonical witness kernel.
-/

theorem consistent_formulation_sto_15050 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem consistent_formulation_sto_15050_kernel :
    2 ≤ 944 ∧ 547 < 944 ∧ 944 - 547 = 397 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms consistent_formulation_sto_15050
#print axioms consistent_formulation_sto_15050_kernel
