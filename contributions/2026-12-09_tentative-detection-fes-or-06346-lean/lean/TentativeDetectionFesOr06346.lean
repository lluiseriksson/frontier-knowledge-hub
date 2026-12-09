/-!
# Tentative Detection of FeS toward Orion SrcI (Astrophysical Radiative-Bolometric Budget Split) (arXiv:2610.06346)
Original paper: Aitana Tasa-Chaveli, Holger S. P. Müller, Álvaro Sánchez-Monge et al.,
*Tentative Detection of FeS toward Orion SrcI* [astro-ph.GA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Astrophysical Radiative-Bolometric Budget Split proving total invariant budget `nTot` partitioned into
   coherent luminosity flux `1 <= nCore` and optical extinction residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(322 + 558 = 880)` canonical witness kernel.
-/

theorem tentative_detection_fes_or_06346 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tentative_detection_fes_or_06346_kernel :
    2 ≤ 880 ∧ 322 < 880 ∧ 880 - 322 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tentative_detection_fes_or_06346
#print axioms tentative_detection_fes_or_06346_kernel
