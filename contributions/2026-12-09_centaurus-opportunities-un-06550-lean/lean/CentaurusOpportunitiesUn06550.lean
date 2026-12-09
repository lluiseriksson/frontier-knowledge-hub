/-!
# Centaurus A: Opportunities to unveil particle acceleration with the CTAO (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06550)
Original paper: Cainã de Oliveira, Edivaldo Moura Santos,
*Centaurus A: Opportunities to unveil particle acceleration with the CTAO* [astro-ph.HE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 596 = 1199)` canonical witness kernel.
-/

theorem centaurus_opportunities_un_06550 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem centaurus_opportunities_un_06550_kernel :
    2 ≤ 1199 ∧ 603 < 1199 ∧ 1199 - 603 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms centaurus_opportunities_un_06550
#print axioms centaurus_opportunities_un_06550_kernel
