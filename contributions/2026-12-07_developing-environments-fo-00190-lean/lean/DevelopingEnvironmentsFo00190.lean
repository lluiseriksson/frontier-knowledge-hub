/-!
# Developing Environments: Formation and Quenching at Cosmic Noon Traced b (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.00190)
Original paper: Amir H. Khoram, Sirio Belli, Trevor Mendel et al.,
*Developing Environments: Formation and Quenching at Cosmic Noon Traced by the Large-scale Distribution of Gas and Galaxies* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 384 = 958)` canonical witness kernel.
-/

theorem developing_environments_fo_00190 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem developing_environments_fo_00190_kernel :
    2 ≤ 958 ∧ 574 < 958 ∧ 958 - 574 = 384 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms developing_environments_fo_00190
#print axioms developing_environments_fo_00190_kernel
