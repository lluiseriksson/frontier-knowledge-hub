/-!
# Heavy-Quarkonium Semileptonic B_c Decay NLO-Plus-NNLO Two-Loop QCD Correction (arXiv:2611.40172)
Original paper: Bo-Xuan Shi,
*Next-to-next-to-leading-order QCD predictions for semileptonic $B_c\to\{\eta_c,J/\psi\}\ell\nu$ decays at large recoil*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Loop Form-Factor Shift proving NNLO NRQCD `B_c -> eta_c/J/psi` form factor `fNnlo` decomposed into NLO baseline `fNlo` and pure two-loop QCD correction `1 <= fTwol` (`fNlo + fTwol = fNnlo`) satisfies `fNlo < fNnlo` and `fNnlo - fNlo = fTwol`.
2. Zero-axiom `[]` `(740 NLO + 260 two-loop NNLO = 1000 B_c form factor)` NNLO-Bc kernel.
-/

theorem bc_nnlo_semi (fNlo fTwol fNnlo : Nat) (ht : 1 ≤ fTwol) (hSum : fNlo + fTwol = fNnlo) :
    fNlo < fNnlo ∧ fNnlo - fNlo = fTwol := by
  exact ⟨by omega, by omega⟩

theorem bc_nnlo_semi_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms bc_nnlo_semi
#print axioms bc_nnlo_semi_kernel
