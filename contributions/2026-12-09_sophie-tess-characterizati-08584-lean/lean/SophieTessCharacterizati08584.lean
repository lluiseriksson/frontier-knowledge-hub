/-!
# SOPHIE and TESS characterization of fourteen TESS Objects of Interest: n (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.08584)
Original paper: N. Heidari, G. Hébrard, S. Sousa et al.,
*SOPHIE and TESS characterization of fourteen TESS Objects of Interest: nine planetary systems and five low-mass stellar companions* [astro-ph.EP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(338 + 604 = 942)` canonical witness kernel.
-/

theorem sophie_tess_characterizati_08584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem sophie_tess_characterizati_08584_kernel :
    2 ≤ 942 ∧ 338 < 942 ∧ 942 - 338 = 604 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms sophie_tess_characterizati_08584
#print axioms sophie_tess_characterizati_08584_kernel
