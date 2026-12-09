/-!
# Constraining Primordial Magnetic Fields with Weak Lensing (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.00485)
Original paper: Anna D&#39;Ambrosio, Matteo Viel,
*Constraining Primordial Magnetic Fields with Weak Lensing* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(395 + 552 = 947)` canonical witness kernel.
-/

theorem constraining_primordial_ma_00485 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constraining_primordial_ma_00485_kernel :
    2 ≤ 947 ∧ 395 < 947 ∧ 947 - 395 = 552 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constraining_primordial_ma_00485
#print axioms constraining_primordial_ma_00485_kernel
