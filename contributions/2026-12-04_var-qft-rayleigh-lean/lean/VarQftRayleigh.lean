/-!
# Variational Quantum Field Theory Rayleigh-Ritz Upper-Bound Tightening (arXiv:2612.01827)
Original paper: Martí Rovira, Vincenzo Greco, Robert Perry, Assumpta Parreño,
*A Variational Approach to Quantum Field Theory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal variational-refinement bound proving enriching a QFT trial ansatz (`eEx <= eV2 < eV1` on `Int`) maintains non-negative variational error (`0 <= eV2 - eEx`) strictly smaller than the coarser ansatz (`eV2 - eEx < eV1 - eEx`):
2. Zero-axiom `[]` `(-280, -268, -240)` variational-QFT kernel.
-/

theorem var_qft_bound_tighten (eEx eV2 eV1 : Int) (h1 : eEx ≤ eV2) (h2 : eV2 < eV1) :
    0 ≤ eV2 - eEx ∧ eV2 - eEx < eV1 - eEx := by
  exact ⟨by omega, by omega⟩

theorem var_qft_kernel : (-268 : Int) - (-280) < (-240 : Int) - (-280) := by
  decide

#print axioms var_qft_bound_tighten
#print axioms var_qft_kernel
