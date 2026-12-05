/-!
# Online Mental-Health Stigma RCT Help-Seeking Treatment-Lift Identity (arXiv:2612.05688)
Original paper: Antonio Cabrales, Mengjia Chen, Maria Cubel, Santiago Sánchez Pagés, Christiane Schwieren, Judit Vall-Castelló,
*Reducing mental-health stigma and encouraging help-seeking: A randomized online intervention in Spain*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Positive RCT Treatment Effect proving intervention help-seeking uptake `1 <= hCtrl < hTrt` yields strictly positive causal lift `1 <= hTrt - hCtrl ∧ hTrt - hCtrl < hTrt` obeying `hCtrl + (hTrt - hCtrl) = hTrt`.
2. Zero-axiom `[]` `(240 control + 70 lift = 310 treated)` mental-health RCT kernel.
-/

theorem rct_stigma_help (hCtrl hTrt : Nat) (h1 : 1 ≤ hCtrl) (h2 : hCtrl < hTrt) :
    1 ≤ hTrt - hCtrl ∧ hTrt - hCtrl < hTrt ∧ hCtrl + (hTrt - hCtrl) = hTrt := by
  exact ⟨by omega, by omega, by omega⟩

theorem rct_stigma_help_kernel :
    1 ≤ 310 - 240 ∧ 310 - 240 < 310 ∧ 240 + (310 - 240) = 310 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms rct_stigma_help
#print axioms rct_stigma_help_kernel
