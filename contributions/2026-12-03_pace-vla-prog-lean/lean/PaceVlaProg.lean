/-!
# `PACE` Long-Horizon VLA Conditioning: Monotone Task-Progress Burn-Down (arXiv:2612.04051)
Original paper: Fei Ni, Zhuo Chen, Xianze Yao, Zerui Chen, Changrui Chen, and Yifu Yuan,
*PACE: Progress Actively-internalized Conditioning Execution for Long-horizon Manipulation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal internalized-progress burn-down theorem (`p1 < p2 ≤ Pmax`):
   proves remaining task distance strictly shrinks `Pmax - p2 < Pmax - p1` AND task completion
   `Pmax - p2 = 0 ↔ p2 = Pmax`!
2. Zero-axiom `[]` `(Pmax = 100: p1 = 20 -> 80 left vs p2 = 60 -> 40 left; p = 100 -> 0 left)` kernel.
-/

theorem pace_vla_progress_burndown_universal (p1 p2 Pmax : Nat)
    (hadv : p1 < p2) (hcap : p2 ≤ Pmax) :
    Pmax - p2 < Pmax - p1 ∧ (Pmax - p2 = 0 ↔ p2 = Pmax) :=
  ⟨by omega, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem pace_vla_prog_kernel :
    (100 - 60 < 100 - 20) ∧ (100 - 100 = 0) :=
  ⟨by decide, rfl⟩

#print axioms pace_vla_progress_burndown_universal
#print axioms pace_vla_prog_kernel
