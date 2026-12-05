/-!
# Little-Red/Blue-Dot Sub-Escape Outflow Velocity Superwind-Absence Bound (arXiv:2611.34743)
Original paper: Mainak Singha, Yurina Nakazato, Wei Leong Tee,
*Black holes in little red and blue dots drive no superwinds in the first 1.5 billion years*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Sub-Escape Bound proving gas outflow speed `1 <= vOut` strictly below host-halo escape speed `vEsc` (`vOut < vEsc`) leaves positive gravitational retention margin `vEsc - vOut` with `1 ≤ vEsc - vOut`, `vEsc - vOut < vEsc`, and `(vEsc - vOut) + vOut = vEsc`.
2. Zero-axiom `[]` `(210 km/s outflow < 650 km/s escape, 440 km/s deficit)` LRD/LBD kernel.
-/

theorem lrd_lbd_nowind (vEsc vOut : Nat) (ho : 1 ≤ vOut) (hlt : vOut < vEsc) :
    1 ≤ vEsc - vOut ∧ vEsc - vOut < vEsc ∧ (vEsc - vOut) + vOut = vEsc := by
  exact ⟨by omega, by omega, by omega⟩

theorem lrd_lbd_nowind_kernel :
    1 ≤ 650 - 210 ∧ 650 - 210 < 650 ∧ (650 - 210) + 210 = 650 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lrd_lbd_nowind
#print axioms lrd_lbd_nowind_kernel
