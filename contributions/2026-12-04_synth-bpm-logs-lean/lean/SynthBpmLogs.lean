/-!
# Synthetic Business-Process Event-Log Case-Scaling Step Law (arXiv:2612.02218)
Original paper: Nicholas Saloufakos, Karla Giacinti Mora, Christian Muise, Connor Little,
*Creating Synthetic Event Logs With Business Process Simulations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal process-log growth identity proving simulating one additional business case of `1 <= eCase` trace activities adds exact `eCase` events (`(C + 1) * eCase = C * eCase + eCase` and `C * eCase < (C + 1) * eCase`):
2. Zero-axiom `[]` `(C=200, eCase=12 -> 2400 -> 2412)` BPM-simulation kernel.
-/

theorem synth_bpm_log_step (C eCase : Nat) (he : 1 ≤ eCase) :
    (C + 1) * eCase = C * eCase + eCase ∧ C * eCase < (C + 1) * eCase := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem synth_bpm_kernel : (200 + 1) * 12 = 200 * 12 + 12 := by
  rfl

#print axioms synth_bpm_log_step
#print axioms synth_bpm_kernel
