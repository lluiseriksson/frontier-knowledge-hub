/-!
# Single Photons Carry the Clock: Bidirectional Quantum Synchronization (arXiv:2612.01548)
Original paper: Joscha Hanel, Zenghui Jiang, Jialiang Wang, Eddy Patrick Rugeramigabo, Fabian Klingmann et al.,
*Single Photons Carry the Clock: Deterministic Quantum Synchronization over an Intercity Fiber Link*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bidirectional single-photon Einstein--Poincaré clock-offset & fiber-delay
   exact-decoupling theorem:
   from forward arrival `tB = tA + tau + delta` and return arrival `tA' = tB' + tau - delta`,
   proves simultaneously:
   - `(tB - tA) + (tA' - tB') = 2 * tau` (exact fiber flight time independent of clock offset!),
   - `(tB - tA) - (tA' - tB') = 2 * delta` (exact clock offset independent of fiber length!).
2. Zero-axiom `[]` `(tau = 150, delta = 11 -> dAB = 161, dBA = 139 -> sum = 300, diff = 22)` kernel.
-/

theorem quantum_clock_sync_decoupling_universal (tau delta tA tBp : Int) :
    let tB := tA + tau + delta
    let tAp := tBp + tau - delta
    ((tB - tA) + (tAp - tBp) = 2 * tau) ∧
    ((tB - tA) - (tAp - tBp) = 2 * delta) := by
  dsimp only
  exact ⟨by omega, by omega⟩

theorem qclock_single_phot_kernel :
    ((161 + 139 : Int) = 2 * 150) ∧ ((161 - 139 : Int) = 2 * 11) :=
  ⟨rfl, rfl⟩

#print axioms quantum_clock_sync_decoupling_universal
#print axioms qclock_single_phot_kernel
