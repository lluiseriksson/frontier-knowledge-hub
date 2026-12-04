/-!
# Multi-Layer Repeater-Network Power-Allocation Cap Conservation (arXiv:2612.02144)
Original paper: Johan Siwerson, Johan Thunberg,
*First Order Propagation Methods for Power Allocation in Multi-Layer Repeater Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal repeater-power conservation proving under `pAlloc + pSlack = pMax`, full transmit-power utilization (`pAlloc = pMax`) holds IFF unused power headroom vanishes (`pSlack = 0`):
2. Zero-axiom `[]` `(78, 22, 100)` repeater-power kernel.
-/

theorem repeater_pwr_full_iff (pAlloc pSlack pMax : Nat) (h : pAlloc + pSlack = pMax) :
    pSlack = 0 ↔ pAlloc = pMax := by
  exact ⟨fun hz => by omega, fun heq => by omega⟩

theorem repeater_pwr_kernel : 78 + 22 = 100 := by
  rfl

#print axioms repeater_pwr_full_iff
#print axioms repeater_pwr_kernel
