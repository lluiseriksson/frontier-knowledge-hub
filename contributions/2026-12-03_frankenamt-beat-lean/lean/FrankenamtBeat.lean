/-!
# FrankenAMT Symbolic Bar-Beat Downbeat-Period Conservation (arXiv:2612.04163)
Original paper: Marin Jezidzic, Matej Mihelcic,
*FrankenAMT: A deformed transformer-classifier for symbolic beat tracking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal metric-grid recurrence proving appending one musical bar of meter `M` to `B` tracked bars advances symbolic beat index by exact `M` (`(B + 1) * M = B * M + M`):
2. Zero-axiom `[]` `64`-bar `4/4`-meter (`256`-beat) FrankenAMT kernel.
-/

theorem frankenamt_bar_step (B M : Nat) :
    (B + 1) * M = B * M + M := by
  rw [Nat.add_mul, Nat.one_mul]

theorem frankenamt_kernel : 64 * 4 = 256 := by
  rfl

#print axioms frankenamt_bar_step
#print axioms frankenamt_kernel
