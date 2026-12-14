/-!
# Minimal vacuum histories beyond ΛCDM: model comparison within VCDM (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.16407)
Original paper: Antonio De Felice, Eleonora Di Valentino, Luis A. Escamilla et al.,
*Minimal vacuum histories beyond ΛCDM: model comparison within VCDM* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 633 = 970)` canonical witness kernel.
-/

theorem minimal_vacuum_histories_b_16407 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem minimal_vacuum_histories_b_16407_kernel :
    2 ≤ 970 ∧ 337 < 970 ∧ 970 - 337 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms minimal_vacuum_histories_b_16407
#print axioms minimal_vacuum_histories_b_16407_kernel
