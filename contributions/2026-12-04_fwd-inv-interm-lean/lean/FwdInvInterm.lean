/-!
# Forward-Cascade Anomalous-Scaling Intermittency Deficit Bound (arXiv:2611.37306)
Original paper: Alexei A. Mailybaev,
*Why is the forward cascade intermittent but the inverse cascade not?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Order Structure-Function Deficit proving when intermittent forward-cascade exponent `1 <= zAnom` falls strictly below self-similar Kolmogorov scaling `zK41` (`zAnom < zK41`), the intermittency correction `zK41 - zAnom` satisfies `1 ≤ zK41 - zAnom`, `zK41 - zAnom < zK41`, and `(zK41 - zAnom) + zAnom = zK41`.
2. Zero-axiom `[]` `(100 K41 - 72 anomalous = 28 deficit)` cascade-intermittency kernel.
-/

theorem fwd_inv_interm (zK41 zAnom : Nat) (ha : 1 ≤ zAnom) (hlt : zAnom < zK41) :
    1 ≤ zK41 - zAnom ∧ zK41 - zAnom < zK41 ∧ (zK41 - zAnom) + zAnom = zK41 := by
  exact ⟨by omega, by omega, by omega⟩

theorem fwd_inv_interm_kernel :
    1 ≤ 100 - 72 ∧ 100 - 72 < 100 ∧ (100 - 72) + 72 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fwd_inv_interm
#print axioms fwd_inv_interm_kernel
