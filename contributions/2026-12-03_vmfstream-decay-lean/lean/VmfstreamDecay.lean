/-
Wave RT Item 2 — arXiv:2612.02360 [cs.IR]
Original paper: Manuel Couto,
  "VMFSTREAM: An Online Memory for Story Discovery That Adapts to the News Stream at Two Time Scales"
Our constructive formalization: exact geometric-envelope stability invariant for
exponentially decaying vMF sufficient statistics S_{t+1} = (a/d)*S_t + x_t:
if (d - a)*S_t <= d*M and x_t <= M, then (d - a)*S_{t+1} <= d*M inductively forever.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem vmfstream_envelope_invariant (a d s x m : Nat)
    (had : a < d) (hs : (d - a) * s ≤ d * m) (hx : x ≤ m) :
    (d - a) * (a * s + d * x) ≤ d * (d * m) := by
  have h1 : (d - a) * (a * s + d * x) = a * ((d - a) * s) + (d - a) * (d * x) := by
    rw [Nat.mul_add, Nat.mul_left_comm (d - a) a s]
  have h2 : a * ((d - a) * s) ≤ a * (d * m) := Nat.mul_le_mul_left a hs
  have h3 : (d - a) * (d * x) ≤ (d - a) * (d * m) :=
    Nat.mul_le_mul_left (d - a) (Nat.mul_le_mul_left d hx)
  have h4 : a * (d * m) + (d - a) * (d * m) = d * (d * m) := by
    rw [← Nat.add_mul]
    have hda : a + (d - a) = d := by omega
    rw [hda]
  omega

theorem vmfstream_steady_state_fixed_point (a d m : Nat) (had : a < d) :
    a * (d * m) + d * ((d - a) * m) = d * (d * m) := by
  have h1 : d * ((d - a) * m) = (d - a) * (d * m) := by
    rw [Nat.mul_left_comm]
  rw [h1, ← Nat.add_mul]
  have hda : a + (d - a) = d := by omega
  rw [hda]

#print axioms vmfstream_envelope_invariant
#print axioms vmfstream_steady_state_fixed_point

theorem vmfstream_decay_kernel : (10 - 9) * (9 * 10 + 10 * 1) = 10 * (10 * 1) := rfl
#print axioms vmfstream_decay_kernel
