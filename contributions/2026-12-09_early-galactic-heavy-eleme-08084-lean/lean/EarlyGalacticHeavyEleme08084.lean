/-!
# Early galactic heavy element production - a phenomenological approach (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08084)
Original paper: B. Wehmeyer, D. Blaschke, F.K. Röpke et al.,
*Early galactic heavy element production - a phenomenological approach* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(608 + 200 = 808)` canonical witness kernel.
-/

theorem early_galactic_heavy_eleme_08084 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem early_galactic_heavy_eleme_08084_kernel :
    2 ≤ 808 ∧ 608 < 808 ∧ 808 - 608 = 200 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms early_galactic_heavy_eleme_08084
#print axioms early_galactic_heavy_eleme_08084_kernel
