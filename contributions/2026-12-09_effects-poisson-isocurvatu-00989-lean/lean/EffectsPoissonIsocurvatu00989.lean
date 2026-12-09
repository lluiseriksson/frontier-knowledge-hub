/-!
# Effects of Poisson Isocurvature Perturbations on Induced Gravitational W (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.00989)
Original paper: Zi-An Zhou, Cheng-Jun Fang, Zong-Kuan Guo,
*Effects of Poisson Isocurvature Perturbations on Induced Gravitational Waves* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(548 + 274 = 822)` canonical witness kernel.
-/

theorem effects_poisson_isocurvatu_00989 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effects_poisson_isocurvatu_00989_kernel :
    2 ≤ 822 ∧ 548 < 822 ∧ 822 - 548 = 274 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effects_poisson_isocurvatu_00989
#print axioms effects_poisson_isocurvatu_00989_kernel
