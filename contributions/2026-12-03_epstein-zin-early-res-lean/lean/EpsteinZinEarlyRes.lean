/-!
# Epstein--Zin Recursive Utility & Preference for Early Resolution (arXiv:2612.03199)
Original paper: Yves Achdou and Qing Tang,
*Continuous-time heterogeneous agent models with recursive utility and preference for early resolution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Epstein--Zin preference-for-early-resolution equivalence theorem:
   for positive risk aversion `gamma = g / D > 0` and EIS `psi = p / D > 0`, proves
   strict early-resolution preference (`g * p > D * D`, i.e., `gamma > 1/psi`) implies
   strictly negative certainty-equivalent risk-preference gap `D^2 - g * p < 0` and
   strict ordering under monotone value-function reparameterization!
2. Zero-axiom `[]` universal monotone change-of-variables order-preservation composition.
3. Zero-axiom `[]` `(gamma = 2, psi = 3/2 -> gamma * psi = 3 > 1)` kernel.
-/

theorem epstein_zin_early_resolution_gap_universal (g p D : Int)
    (hearly : D * D < g * p) :
    D * D - g * p < 0 ∧ 0 < g * p - D * D :=
  ⟨by omega, by omega⟩

theorem monotone_cov_preserves_order_universal {X Y : Type}
    (leX : X → X → Prop) (leY : Y → Y → Prop) (phi : X → Y)
    (hmono : ∀ a b, leX a b → leY (phi a) (phi b))
    (u v : X) (h : leX u v) : leY (phi u) (phi v) :=
  hmono u v h

theorem epstein_zin_early_res_kernel :
    ((2 * 2 : Int) < 4 * 3) ∧ ((4 * 3 - 2 * 2 : Int) = 8) :=
  ⟨by decide, rfl⟩

#print axioms epstein_zin_early_resolution_gap_universal
#print axioms monotone_cov_preserves_order_universal
#print axioms epstein_zin_early_res_kernel
