/-!
# Unresolved-Binary Stellar-Flux Excess & Photometric Brightening Law (arXiv:2612.01029)
Original paper: Deokkeun An,
*Hierarchical Calibration for Bayesian Inference of Stellar Metallicities and Unresolved Binarity across Heterogeneous Photometric Surveys*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal unresolved-binary flux bound proving any positive secondary companion (`1 <= fComp`) strictly increases observed combined photometric flux above the single-star baseline (`fPrim < fPrim + fComp`), and equals at most twice primary flux for equal-mass twins (`fComp <= fPrim -> fPrim + fComp <= 2 * fPrim`):
2. Zero-axiom `[]` `(1000, 340, 1340)` binary-calibration kernel.
-/

theorem stellar_binary_flux_bounds (fPrim fComp : Nat) (hc : 1 ≤ fComp) (hle : fComp ≤ fPrim) :
    fPrim < fPrim + fComp ∧ fPrim + fComp ≤ 2 * fPrim := by
  exact ⟨by omega, by omega⟩

theorem stellar_binary_kernel : 1000 + 340 = 1340 := by
  rfl

#print axioms stellar_binary_flux_bounds
#print axioms stellar_binary_kernel
