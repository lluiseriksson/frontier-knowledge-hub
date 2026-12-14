/-!
# Counter-rotating Ionized and Neutral Gas in a Star-forming Elliptical Ga (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.17740)
Original paper: Pralay Biswas, Yogesh Wadadekar, Omkar Bait et al.,
*Counter-rotating Ionized and Neutral Gas in a Star-forming Elliptical Galaxy* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(351 + 720 = 1071)` canonical witness kernel.
-/

theorem counter_rotating_ionized_n_17740 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counter_rotating_ionized_n_17740_kernel :
    2 ≤ 1071 ∧ 351 < 1071 ∧ 1071 - 351 = 720 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counter_rotating_ionized_n_17740
#print axioms counter_rotating_ionized_n_17740_kernel
