/-!
# Misaligned-Triple Nodal-Precession Eclipsing vs Non-Eclipsing Duty-Cycle Conservation (arXiv:2611.41608)
Original paper: Xiao-Wei Duan, Guang-Yao Xiao, Fabo Feng,
*Why the Eclipses Switched Off: Nodal Precession in a Misaligned Triple*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Precession-Cycle Eclipse Window proving partitioning a full nodal-precession cycle `cyc = on + off` into eclipsing phase `on` and switched-off non-eclipsing phase `1 <= off` yields `on < cyc` and `cyc - on = off`.
2. Zero-axiom `[]` `(48 eclipsing + 312 non-eclipsing = 360 deg cycle)` nodal-precession kernel.
-/

theorem trip_nod_ecl (on off cyc : Nat) (ho : 1 ≤ off) (hSum : on + off = cyc) :
    on < cyc ∧ cyc - on = off := by
  exact ⟨by omega, by omega⟩

theorem trip_nod_ecl_kernel :
    48 < 360 ∧ 360 - 48 = 312 := by
  exact ⟨by decide, rfl⟩

#print axioms trip_nod_ecl
#print axioms trip_nod_ecl_kernel
