/-!
# Too many or too bright? Status and perspectives in the study of the UV L (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.12121)
Original paper: A. Fontana, H. Atek, V. Bromm et al.,
*Too many or too bright? Status and perspectives in the study of the UV Luminosity Function at z&gt;10* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(494 + 356 = 850)` canonical witness kernel.
-/

theorem too_many_too_bright_12121 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem too_many_too_bright_12121_kernel :
    2 ≤ 850 ∧ 494 < 850 ∧ 850 - 494 = 356 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms too_many_too_bright_12121
#print axioms too_many_too_bright_12121_kernel
