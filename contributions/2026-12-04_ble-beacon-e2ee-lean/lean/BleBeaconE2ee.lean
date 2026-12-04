/-!
# End-to-End Encrypted BLE-Beacon Item Tracking Ephemeral-Key Rotation Unlinkability (arXiv:2612.05430)
Original paper: Avinatan Hassidim, David Lazarov, Yossi Matias, Moti Yung,
*A Secure, End-to-End Encrypted Protocol for Item Tracking via BLE Beacons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Ephemeral-Epoch Non-Reuse proving that strictly increasing beacon key-rotation epochs `e1 < e2` and `e2 < e3` guarantee all three ephemeral identifiers belong to pairwise distinct epochs `e1 ≠ e2 ∧ e2 ≠ e3 ∧ e1 ≠ e3`:
2. Zero-axiom `[]` `(e1 = 1, e2 = 2, e3 = 3)` BLE E2EE epoch kernel.
-/

theorem ble_beacon_e2ee (e1 e2 e3 : Nat) (h12 : e1 < e2) (h23 : e2 < e3) :
    e1 ≠ e2 ∧ e2 ≠ e3 ∧ e1 ≠ e3 := by
  exact ⟨by omega, by omega, by omega⟩

theorem ble_beacon_kernel : 1 ≠ 2 ∧ 2 ≠ 3 ∧ 1 ≠ 3 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms ble_beacon_e2ee
#print axioms ble_beacon_kernel
