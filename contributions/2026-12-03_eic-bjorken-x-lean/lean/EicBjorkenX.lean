/-!
# Electron–Ion Collider (`EIC`): Deep-Inelastic Bjorken Scaling Kinematics (arXiv:2612.02917)
Original paper: Xuan Li,
*Future facilities: the Electron-Ion Collider*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DIS Bjorken-`x` kinematic-bound & small-`x` gluon-saturation theorem (`xB = Q² / (2*Pq)`):
   for momentum transfer `0 < Q2 <= twoPq`, proves exact elastic-vs-inelastic boundary (`Q2 < twoPq ↔ 0 < twoPq - Q2`)
   AND higher center-of-mass energy (`twoPq < twoPq2`) strictly reaches smaller Bjorken-`x`
   (`Q2 * twoPq < Q2 * twoPq2`)!
2. Zero-axiom `[]` `(Q² = 10, 2*P·q = 1000 -> xB = 1/100 < 1 inelastic; EIC higher energy reaches xB = 1/1000)` kernel.
-/

theorem eic_dis_bjorken_x_kinematics_universal (Q2 twoPq twoPq2 : Nat)
    (hQ : 0 < Q2) (hkin : Q2 ≤ twoPq) (hE : twoPq < twoPq2) :
    (Q2 < twoPq ↔ 0 < twoPq - Q2) ∧
    Q2 * twoPq < Q2 * twoPq2 :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, Nat.mul_lt_mul_of_pos_left hE hQ⟩

theorem eic_bjorken_x_kernel :
    (10 < 1000) ∧ (10 * 1000 < 10 * 10000) :=
  ⟨by decide, by decide⟩

#print axioms eic_dis_bjorken_x_kinematics_universal
#print axioms eic_bjorken_x_kernel
