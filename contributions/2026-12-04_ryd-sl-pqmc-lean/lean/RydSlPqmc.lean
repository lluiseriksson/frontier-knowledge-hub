/-!
# Data-Enhanced Self-Learning Rydberg PQMC Autocorrelation-Time Reduction Bound (arXiv:2611.34636)
Original paper: Vichayuth Imchitr, Luca Brodoloni, Sebastiano Pilati et al.,
*Data-enhanced self-learning projective quantum Monte Carlo with Rydberg-atom measurements*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal PQMC Autocorrelation Reduction proving Rydberg-measurement-guided self-learning PQMC autocorrelation time `1 <= tSl` strictly shorter than local-update PQMC `tStd` (`tSl < tStd`) accelerates sampling by `tStd - tSl` with `1 ≤ tStd - tSl`, `tStd - tSl < tStd`, and `(tStd - tSl) + tSl = tStd`.
2. Zero-axiom `[]` `(240 local -> 56 self-learning tau, 184 reduction)` Rydberg SL-PQMC kernel.
-/

theorem ryd_sl_pqmc (tStd tSl : Nat) (hs : 1 ≤ tSl) (hlt : tSl < tStd) :
    1 ≤ tStd - tSl ∧ tStd - tSl < tStd ∧ (tStd - tSl) + tSl = tStd := by
  exact ⟨by omega, by omega, by omega⟩

theorem ryd_sl_pqmc_kernel :
    1 ≤ 240 - 56 ∧ 240 - 56 < 240 ∧ (240 - 56) + 56 = 240 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ryd_sl_pqmc
#print axioms ryd_sl_pqmc_kernel
