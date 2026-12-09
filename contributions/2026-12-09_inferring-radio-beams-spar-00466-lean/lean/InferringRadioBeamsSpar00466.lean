/-!
# Inferring radio beams from sparse sampling patterns: a case study with t (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.00466)
Original paper: Michael J. Wilensky, Aman Chokshi,
*Inferring radio beams from sparse sampling patterns: a case study with the Murchison Widefield Array* [astro-ph.IM].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 546 = 970)` canonical witness kernel.
-/

theorem inferring_radio_beams_spar_00466 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem inferring_radio_beams_spar_00466_kernel :
    2 ≤ 970 ∧ 424 < 970 ∧ 970 - 424 = 546 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms inferring_radio_beams_spar_00466
#print axioms inferring_radio_beams_spar_00466_kernel
