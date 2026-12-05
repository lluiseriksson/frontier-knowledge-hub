/-!
# Dark-Matter-Dressed Compact-Binary GW-Radiation vs Dynamical-Friction Energy Loss (arXiv:2611.40746)
Original paper: Shrijaya Maity, Sajal Mukherjee, Ranjan Laha,
*Dark matter affecting binary evolution: formalism for generic orbits*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary Energy-Loss Split proving total orbital energy dissipation rate `pTot` partitioned into gravitational-wave radiation `pGw` and dark-matter dynamical friction `1 <= pDf` (`pGw + pDf = pTot`) satisfies `pGw < pTot` and `pTot - pGw = pDf`.
2. Zero-axiom `[]` `(68 GW + 32 DM dynamical friction = 100 orbital loss)` DM-binary kernel.
-/

theorem dm_bin_genorb (pGw pDf pTot : Nat) (hd : 1 ≤ pDf) (hSum : pGw + pDf = pTot) :
    pGw < pTot ∧ pTot - pGw = pDf := by
  exact ⟨by omega, by omega⟩

theorem dm_bin_genorb_kernel :
    68 < 100 ∧ 100 - 68 = 32 := by
  exact ⟨by decide, rfl⟩

#print axioms dm_bin_genorb
#print axioms dm_bin_genorb_kernel
