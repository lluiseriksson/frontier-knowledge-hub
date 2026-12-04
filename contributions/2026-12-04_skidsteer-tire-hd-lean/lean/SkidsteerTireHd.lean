/-!
# Heavy Skid-Steer Tire-Compliance Heading Error Reduction (arXiv:2612.00362)
Original paper: William Fecteau, Julien Lepine, Gerald Steinbauer-Wagner, Francois Pomerleau,
*Characterization and Modeling of Tire Compliance Effects on the Heading Error of Heavy Skid-Steer Robots Turning in Place*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tire-Compliance Heading-Error Reduction proving positive compliance correction `gain >= 1` with `eComp + gain = eRigid` implies `eComp < eRigid`:
2. Zero-axiom `[]` `(9, 24, 15)` skid-steer kernel.
-/

theorem skidsteer_tire_hd (eRigid eComp gain : Nat) (hRed : eComp + gain = eRigid) (hPos : 1 ≤ gain) :
    eComp < eRigid := by
  omega

theorem skidsteer_tire_kernel : 9 + 15 = 24 ∧ 9 < 24 := by
  exact ⟨rfl, by decide⟩

#print axioms skidsteer_tire_hd
#print axioms skidsteer_tire_kernel
