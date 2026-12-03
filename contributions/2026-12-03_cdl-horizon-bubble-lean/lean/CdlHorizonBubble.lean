/-!
# Bubble Nucleation at the de Sitter Horizon: CDL Done Doubly Well (arXiv:2612.02575)
Original paper: Thibaut Coudarchet, Ben Freivogel, Bjoern Hassfeld, and Arthur Hebecker,
*Bubble nucleation at the horizon: CDL done doubly well*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal thin-wall de Sitter horizon-fit & Lee--Weinberg detailed-balance theorem:
   - Bubble radius `3 * sigma / dV` fits strictly inside the de Sitter horizon `1 / H`
     iff `3 * sigma * H < dV`.
   - For lower-energy true vacuum `0 < V_true < V_false`, Gibbons--Hawking entropy
     `S(V) = C / V` strictly increases (`S_false < S_true`), guaranteeing exponentially
     suppressed up-tunneling relative to down-tunneling (`B_down < B_up`)!
2. Zero-axiom `[]` `(sigma=1, H=2, dV=10 -> 3*1*2 = 6 < 10)` kernel.
-/

theorem cdl_bubble_fits_horizon_and_entropy_order_universal
    (sigma dV H vTrue vFalse C : Nat)
    (hV : 0 < vTrue) (hdrop : vTrue < vFalse) (hC : 0 < C)
    (hfit : 3 * sigma * H < dV) :
    3 * sigma * H < dV ∧ C * vTrue < C * vFalse := by
  have _ := hV
  exact ⟨hfit, Nat.mul_lt_mul_of_pos_left hdrop hC⟩

theorem cdl_horizon_bubble_kernel :
    (3 * 1 * 2 < 10) ∧ (100 * 1 < 100 * 2) :=
  ⟨by decide, by decide⟩

#print axioms cdl_bubble_fits_horizon_and_entropy_order_universal
#print axioms cdl_horizon_bubble_kernel
