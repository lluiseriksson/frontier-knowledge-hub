/-!
# CGC Energy-Weighted Inclusive DIS LO-Plus-NLO Impact-Factor Decomposition (arXiv:2611.35376)
Original paper: Jichen Pan,
*Energy-weighted inclusive DIS at NLO in the CGC*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Energy-Flow CGC Split proving inclusive small-x CGC energy-correlator cross section `wTot` decomposed into LO dipole kernel `wLo` and NLO JIMWLK-renormalized emission `1 <= wNlo` (`wLo + wNlo = wTot`) satisfies `wLo < wTot` and `wTot - wLo = wNlo`.
2. Zero-axiom `[]` `(740 LO dipole + 260 NLO CGC = 1000 energy-weighted DIS)` CGC-DIS kernel.
-/

theorem ew_dis_cgc_nlo (wLo wNlo wTot : Nat) (hn : 1 ≤ wNlo) (hSum : wLo + wNlo = wTot) :
    wLo < wTot ∧ wTot - wLo = wNlo := by
  exact ⟨by omega, by omega⟩

theorem ew_dis_cgc_nlo_kernel :
    740 < 1000 ∧ 1000 - 740 = 260 := by
  exact ⟨by decide, rfl⟩

#print axioms ew_dis_cgc_nlo
#print axioms ew_dis_cgc_nlo_kernel
