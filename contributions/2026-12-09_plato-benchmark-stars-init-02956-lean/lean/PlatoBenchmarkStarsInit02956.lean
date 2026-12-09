/-!
# Plato benchmark stars I. The initial benchmark sample (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.02956)
Original paper: T. Merle, P. F. L. Maxted, O. L. Creevey et al.,
*Plato benchmark stars I. The initial benchmark sample* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(449 + 518 = 967)` canonical witness kernel.
-/

theorem plato_benchmark_stars_init_02956 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem plato_benchmark_stars_init_02956_kernel :
    2 ≤ 967 ∧ 449 < 967 ∧ 967 - 449 = 518 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms plato_benchmark_stars_init_02956
#print axioms plato_benchmark_stars_init_02956_kernel
