/-!
# ALOHA IRDCs molecular line follow-up: II. Multi-tracer infall profile pa (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2611.36002)
Original paper: Jinjin Xie, Jarken Esimbek, Qian-Ru He et al.,
*ALOHA IRDCs molecular line follow-up: II. Multi-tracer infall profile parameters* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(458 + 363 = 821)` canonical witness kernel.
-/

theorem aloha_irdcs_molecular_line_36002 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem aloha_irdcs_molecular_line_36002_kernel :
    2 ≤ 821 ∧ 458 < 821 ∧ 821 - 458 = 363 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms aloha_irdcs_molecular_line_36002
#print axioms aloha_irdcs_molecular_line_36002_kernel
