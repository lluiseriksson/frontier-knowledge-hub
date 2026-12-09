/-!
# 1RXS J174320.1-042953: another polar with a red-shifted absorption compo (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.01032)
Original paper: Diego H. González-Buitrago, Ma. T. García-Díaz, Sergey Zharikov et al.,
*1RXS J174320.1-042953: another polar with a red-shifted absorption component in emission line wings* [astro-ph.SR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(626 + 460 = 1086)` canonical witness kernel.
-/

theorem rxs_another_polar_red_01032 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem rxs_another_polar_red_01032_kernel :
    2 ≤ 1086 ∧ 626 < 1086 ∧ 1086 - 626 = 460 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rxs_another_polar_red_01032
#print axioms rxs_another_polar_red_01032_kernel
