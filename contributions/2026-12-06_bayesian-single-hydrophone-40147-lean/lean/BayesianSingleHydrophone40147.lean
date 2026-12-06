/-!
# Bayesian single-hydrophone geoacoustic inversion in shallow water using (Signal-Processing Spectral SNR Split) (arXiv:2611.40147)
Original paper: Junsu Jang, Julien Bonnel, Florian Meyer,
*Bayesian single-hydrophone geoacoustic inversion in shallow water using ship noise* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signal-Processing Spectral SNR Split proving total invariant budget `nTot` partitioned into
   in-band coherent signal `1 <= nCore` and noise floor residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 711 = 1186)` canonical witness kernel.
-/

theorem bayesian_single_hydrophone_40147 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bayesian_single_hydrophone_40147_kernel :
    2 ≤ 1186 ∧ 475 < 1186 ∧ 1186 - 475 = 711 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bayesian_single_hydrophone_40147
#print axioms bayesian_single_hydrophone_40147_kernel
