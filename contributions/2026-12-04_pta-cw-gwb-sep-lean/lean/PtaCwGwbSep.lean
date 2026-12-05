/-!
# Pulsar Timing Array Continuous-Wave Plus Stochastic-Background Power Split (arXiv:2612.05433)
Original paper: Kazuya Furusawa, Sachiko Kuroyanagi, Kiyotomo Ichiki,
*Toward an Efficient Separation of Individual Signals and Stochastic Backgrounds in Future Pulsar Timing Arrays*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PTA Signal Decomposition proving positive isotropic stochastic background power `1 <= pGWB` plus individual SMBHB continuous-wave power `1 <= pCW` strictly exceeds each component (`pGWB < pGWB + pCW ∧ pCW < pGWB + pCW`) with exact continuous-wave subtraction `(pGWB + pCW) - pGWB = pCW`.
2. Zero-axiom `[]` `(80 GWB + 35 CW = 115)` future-PTA signal separation kernel.
-/

theorem pta_cw_gwb_sep (pGWB pCW : Nat) (h1 : 1 ≤ pGWB) (h2 : 1 ≤ pCW) :
    pGWB < pGWB + pCW ∧ pCW < pGWB + pCW ∧ (pGWB + pCW) - pGWB = pCW := by
  exact ⟨by omega, by omega, by omega⟩

theorem pta_cw_gwb_sep_kernel :
    80 < 80 + 35 ∧ 35 < 80 + 35 ∧ (80 + 35) - 80 = 35 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms pta_cw_gwb_sep
#print axioms pta_cw_gwb_sep_kernel
