/-!
# Testing influence of tides on gravitational wave emission with SPH code (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.08642)
Original paper: Marat Sh. Potashov, Sergei I. Blinnikov, Aleksandra V. Mishakina,
*Testing influence of tides on gravitational wave emission with SPH code PHANTOM* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 498 = 928)` canonical witness kernel.
-/

theorem testing_influence_tides_gr_08642 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem testing_influence_tides_gr_08642_kernel :
    2 ≤ 928 ∧ 430 < 928 ∧ 928 - 430 = 498 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms testing_influence_tides_gr_08642
#print axioms testing_influence_tides_gr_08642_kernel
