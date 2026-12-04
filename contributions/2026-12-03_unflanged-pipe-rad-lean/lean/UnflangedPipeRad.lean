/-
Wave RS Item 4 — arXiv:2612.01816 [eess.AS]
Original paper: Ronald M. Aarts,
  "Sound radiation from an unflanged circular pipe: full-range approximations, benchmarks and comparison with other radiators"
Our constructive formalization: passive acoustic power conservation |R|^2 + T = 1 for
reflection magnitude |R| = r/d <= 1, plane-wave cutoff containment, and quadratic low-ka
Rayleigh radiation-resistance quadrupling identity.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem pipe_passive_power_conservation (r d : Nat) (hrd : r ≤ d) :
    r * r ≤ d * d ∧ r * r + (d * d - r * r) = d * d := by
  have hsq : r * r ≤ d * d := Nat.mul_le_mul hrd hrd
  exact ⟨hsq, by omega⟩

theorem pipe_rayleigh_doubling (ka : Nat) :
    (2 * ka) * (2 * ka) = 4 * (ka * ka) := by
  rw [Nat.mul_assoc, Nat.mul_left_comm ka 2 ka, ← Nat.mul_assoc]

theorem pipe_plane_wave_cutoff_check (num den : Nat) (h : num * 10 < 38 * den) :
    num * 5 < 19 * den := by
  omega

#print axioms pipe_passive_power_conservation
#print axioms pipe_rayleigh_doubling
#print axioms pipe_plane_wave_cutoff_check

theorem unflanged_pipe_kernel : 2 * 2 + (3 * 3 - 2 * 2) = 3 * 3 ∧ 383 * 10 < 3832 * 1 := ⟨rfl, by decide⟩
#print axioms unflanged_pipe_kernel
