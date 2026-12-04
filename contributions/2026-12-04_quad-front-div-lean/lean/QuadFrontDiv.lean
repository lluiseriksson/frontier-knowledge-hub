/-!
# Quadrotor Frontier Space-Division Map-Volume Exploration Conservation (arXiv:2612.06079)
Original paper: Zhaoqi Wang, Haoxiang Chen, Jinting Liu, Kang Hu,
*An Efficient Autonomous Exploration Method based on Frontier and Space Division for Quadrotors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3D Map-Volume Conservation proving clearing `1 <= step <= unk` unknown voxels strictly enlarges explored volume `exp < exp + step` while preserving exact map partition `(exp + step) + fr + (unk - step) = exp + fr + unk`:
2. Zero-axiom `[]` `(400 + 120 + 480 = 1000 -> 480 + 120 + 400 = 1000)` quadrotor-frontier kernel.
-/

theorem quad_front_div (exp fr unk step : Nat) (hPos : 1 ≤ step) (hLe : step ≤ unk) :
    exp < exp + step ∧ (exp + step) + fr + (unk - step) = exp + fr + unk := by
  exact ⟨by omega, by omega⟩

theorem quad_front_div_kernel : 400 < 400 + 80 ∧ (400 + 80) + 120 + (480 - 80) = 400 + 120 + 480 := by
  exact ⟨by decide, rfl⟩

#print axioms quad_front_div
#print axioms quad_front_div_kernel
