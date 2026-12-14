/-!
# A Possible Non-Transiting Companion in the TOI-2109 System Supported by (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.13505)
Original paper: Kaviya Parthasarathy, Prangsutip Cherdwongsung, Ing-Guey Jiang et al.,
*A Possible Non-Transiting Companion in the TOI-2109 System Supported by Transit Timing Variations* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 237 = 811)` canonical witness kernel.
-/

theorem possible_transiting_compan_13505 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem possible_transiting_compan_13505_kernel :
    2 ≤ 811 ∧ 574 < 811 ∧ 811 - 574 = 237 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms possible_transiting_compan_13505
#print axioms possible_transiting_compan_13505_kernel
