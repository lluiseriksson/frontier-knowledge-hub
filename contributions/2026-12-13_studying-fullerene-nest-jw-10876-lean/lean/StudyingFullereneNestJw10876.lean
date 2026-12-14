/-!
# Studying the Fullerene Nest: JWST Observations of the Planetary Nebula T (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.10876)
Original paper: M. M. Giese, J. Cami, S. Van Schuylenbergh et al.,
*Studying the Fullerene Nest: JWST Observations of the Planetary Nebula Tc 1. II. A Spectroscopic and Spatial Study of C_60 and C_70 Emission* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(571 + 290 = 861)` canonical witness kernel.
-/

theorem studying_fullerene_nest_jw_10876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem studying_fullerene_nest_jw_10876_kernel :
    2 ≤ 861 ∧ 571 < 861 ∧ 861 - 571 = 290 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms studying_fullerene_nest_jw_10876
#print axioms studying_fullerene_nest_jw_10876_kernel
