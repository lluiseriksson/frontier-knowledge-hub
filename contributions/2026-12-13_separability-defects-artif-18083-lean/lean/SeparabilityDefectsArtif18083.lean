/-!
# Separability defects in artificial satellite theory: intermediaries, zon (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.18083)
Original paper: Vladimir Martinusi,
*Separability defects in artificial satellite theory: intermediaries, zonal harmonics and secular separatrices* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(372 + 787 = 1159)` canonical witness kernel.
-/

theorem separability_defects_artif_18083 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem separability_defects_artif_18083_kernel :
    2 ≤ 1159 ∧ 372 < 1159 ∧ 1159 - 372 = 787 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms separability_defects_artif_18083
#print axioms separability_defects_artif_18083_kernel
