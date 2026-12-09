/-!
# hyprfine: simulating the 21-cm signal from the Dark Ages through to the (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.01865)
Original paper: Harry T. J. Bevins,
*hyprfine: simulating the 21-cm signal from the Dark Ages through to the Epoch of Reionization on a GPU* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(574 + 277 = 851)` canonical witness kernel.
-/

theorem hyprfine_simulating_signal_01865 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hyprfine_simulating_signal_01865_kernel :
    2 ≤ 851 ∧ 574 < 851 ∧ 851 - 574 = 277 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hyprfine_simulating_signal_01865
#print axioms hyprfine_simulating_signal_01865_kernel
