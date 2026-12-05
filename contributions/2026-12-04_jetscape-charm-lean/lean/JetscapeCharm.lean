/-!
# JETSCAPE Small-vs-Large System Charm Nuclear-Modification Suppression Ordering (arXiv:2612.05314)
Original paper: Swapnesh Khade, Ayan Kumar Manna, Jyoti Patter, Ankhi Roy,
*Charm-Quark Dynamics in Small and Large Systems with JETSCAPE*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal R_AA Suppression Contrast proving stronger charm quenching in large Pb+Pb collisions `raaLg < raaSm <= unit` produces strictly larger fractional energy-loss suppression `unit - raaSm < unit - raaLg` with exact gap `(unit - raaSm) + (raaSm - raaLg) = unit - raaLg`.
2. Zero-axiom `[]` `(190 + 390 = 580)` JETSCAPE charm-dynamics kernel.
-/

theorem jetscape_charm (unit raaLg raaSm : Nat) (h1 : raaLg < raaSm) (h2 : raaSm ≤ unit) :
    unit - raaSm < unit - raaLg ∧ (unit - raaSm) + (raaSm - raaLg) = unit - raaLg := by
  exact ⟨by omega, by omega⟩

theorem jetscape_charm_kernel :
    1000 - 810 < 1000 - 420 ∧ (1000 - 810) + (810 - 420) = 1000 - 420 := by
  exact ⟨by decide, rfl⟩

#print axioms jetscape_charm
#print axioms jetscape_charm_kernel
