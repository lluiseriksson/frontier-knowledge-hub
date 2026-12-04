/-!
# SYNAPSE Cognitive-Experiment Protocol Schedule Step-Additivity Law (arXiv:2612.03842)
Original paper: Puneet Tomar,
*SYNAPSE: a browser-based platform for designing and running cognitive experiments in indoor-environment research*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal session-schedule increment identity proving appending one trial of length `dt` plus inter-trial rest `dr` increases total protocol runtime by exact `dt + dr`:
2. Zero-axiom `[]` 12-trial SYNAPSE protocol kernel.
-/

def protocolTime (k dt dr : Nat) : Nat := k * dt + (k - 1) * dr

theorem synapse_schedule_step_exact (k dt dr : Nat) (hk : 1 ≤ k) :
    protocolTime (k + 1) dt dr = protocolTime k dt dr + (dt + dr) := by
  unfold protocolTime
  have h1 : (k + 1) * dt = k * dt + dt := by rw [Nat.add_mul, Nat.one_mul]
  have h2 : k + 1 - 1 = k := by omega
  have h3 : k * dr = (k - 1) * dr + dr := by
    have hk' : (k - 1) + 1 = k := by omega
    conv => lhs; rw [← hk']
    rw [Nat.add_mul, Nat.one_mul]
  rw [h1, h2, h3]
  omega

theorem synapse_kernel : protocolTime 12 45 15 = 705 ∧ protocolTime 13 45 15 = 765 := by
  exact ⟨rfl, rfl⟩

#print axioms synapse_schedule_step_exact
#print axioms synapse_kernel
