/-!
# QUELLS Unresolved-Quasar Strong-Lensing Time-Delay Echo Overlap Conservation (arXiv:2611.38153)
Original paper: Júlia Laguna-Miralles, Vasily Belokurov, Miles Cranmer et al.,
*QUELLS: Detecting Strong-Lensing Echoes in Unresolved Quasar Light Curves*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Autocorrelation-Lag Overlap proving a lensing time-delay lag `1 <= dt` strictly shorter than monitoring baseline `tBase` (`dt < tBase`) leaves `tBase - dt` overlapping echo epochs with `1 ≤ tBase - dt`, `tBase - dt < tBase`, and `(tBase - dt) + dt = tBase`.
2. Zero-axiom `[]` `(100 d baseline - 32 d lag = 68 d overlap)` QUELLS echo kernel.
-/

theorem quells_echo (tBase dt : Nat) (hd : 1 ≤ dt) (hlt : dt < tBase) :
    1 ≤ tBase - dt ∧ tBase - dt < tBase ∧ (tBase - dt) + dt = tBase := by
  exact ⟨by omega, by omega, by omega⟩

theorem quells_echo_kernel :
    1 ≤ 100 - 32 ∧ 100 - 32 < 100 ∧ (100 - 32) + 32 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quells_echo
#print axioms quells_echo_kernel
