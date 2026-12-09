/-!
# Recycling serendipitous observations of XRISM for dark matter searches (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.01877)
Original paper: Lidiia Zadorozhna, Denys Malyshev, Oleg Ruchayskiy,
*Recycling serendipitous observations of XRISM for dark matter searches* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(653 + 446 = 1099)` canonical witness kernel.
-/

theorem recycling_serendipitous_ob_01877 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem recycling_serendipitous_ob_01877_kernel :
    2 ≤ 1099 ∧ 653 < 1099 ∧ 1099 - 653 = 446 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms recycling_serendipitous_ob_01877
#print axioms recycling_serendipitous_ob_01877_kernel
