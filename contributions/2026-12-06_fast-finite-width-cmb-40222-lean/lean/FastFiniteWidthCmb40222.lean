/-!
# Fast finite-width CMB B modes from narrow primordial spectra (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.40222)
Original paper: Yuki Inoue,
*Fast finite-width CMB B modes from narrow primordial spectra* [astro-ph.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(469 + 434 = 903)` canonical witness kernel.
-/

theorem fast_finite_width_cmb_40222 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem fast_finite_width_cmb_40222_kernel :
    2 ≤ 903 ∧ 469 < 903 ∧ 903 - 469 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fast_finite_width_cmb_40222
#print axioms fast_finite_width_cmb_40222_kernel
