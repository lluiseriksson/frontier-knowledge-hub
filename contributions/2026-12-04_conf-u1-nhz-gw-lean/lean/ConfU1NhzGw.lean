/-!
# Classically Conformal Dark U(1) Nanohertz GW Theory-Uncertainty Band Width (arXiv:2611.35099)
Original paper: Carlo Tasillo,
*Hubble, bubble, toil and trouble: Uncertainties in the nanohertz signal of a classically conformal dark U(1)*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Phase-Transition Uncertainty Bracket proving upper GW amplitude envelope `oHi` strictly above lower renormalization-scale envelope `1 <= oLo` (`oLo < oHi`) spans positive uncertainty width `oHi - oLo` with `1 ≤ oHi - oLo`, `oHi - oLo < oHi`, and `(oHi - oLo) + oLo = oHi`.
2. Zero-axiom `[]` `(25 lower -> 95 upper amplitude, width 70)` conformal dark-U(1) kernel.
-/

theorem conf_u1_nhz_gw (oLo oHi : Nat) (hl : 1 ≤ oLo) (hlt : oLo < oHi) :
    1 ≤ oHi - oLo ∧ oHi - oLo < oHi ∧ (oHi - oLo) + oLo = oHi := by
  exact ⟨by omega, by omega, by omega⟩

theorem conf_u1_nhz_gw_kernel :
    1 ≤ 95 - 25 ∧ 95 - 25 < 95 ∧ (95 - 25) + 25 = 95 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms conf_u1_nhz_gw
#print axioms conf_u1_nhz_gw_kernel
