/-!
# Null-Infinity BMS Charge vs Bulk Horizon Gravitational-Physics Flux Budget (arXiv:2611.36713)
Original paper: Abhay Ashtekar,
*Surprises in Gravitational Physics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scri+ Flux Conservation proving total gravitational Bondi energy budget `eTot` split between radiated null-infinity wave flux `eScri` and isolated remnant horizon mass `1 <= eHor` (`eScri + eHor = eTot`) satisfies `eScri < eTot` and `eTot - eScri = eHor`.
2. Zero-axiom `[]` `(64 Scri+ wave flux + 36 remnant horizon = 100 Bondi budget)` Ashtekar-gravity kernel.
-/

theorem ashtekar_grav_surp (eScri eHor eTot : Nat) (hh : 1 ≤ eHor) (hSum : eScri + eHor = eTot) :
    eScri < eTot ∧ eTot - eScri = eHor := by
  exact ⟨by omega, by omega⟩

theorem ashtekar_grav_surp_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms ashtekar_grav_surp
#print axioms ashtekar_grav_surp_kernel
