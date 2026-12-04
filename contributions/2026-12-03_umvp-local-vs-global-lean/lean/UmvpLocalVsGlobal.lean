/-!
# U-MVP Local Per-View Encoding V-Fold Attention Savings vs Global Cross-View (arXiv:2612.04098)
Original paper: Seungkwon Yang, Gyeongjin Kang, Hwasik Jeong, Byeongjin Kang, Hyeongbhin Cho, Eunbyung Park,
*U-MVP: Encode Locally, Decode Globally for Feed-Forward 3D Gaussian Splatting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact V-fold attention factorization `(v * n)^2 = v * (v * n^2)` proving per-view local encoding saves a strict factor `v` over full cross-view attention for every `v >= 2, n >= 1`:
2. Zero-axiom `[]` 8-view 3DGS kernel.
-/

theorem umvp_global_equals_v_times_local (v n : Nat) :
    (v * n) * (v * n) = v * (v * (n * n)) := by
  rw [Nat.mul_assoc, Nat.mul_left_comm n v n, ← Nat.mul_assoc, Nat.mul_assoc]

theorem umvp_local_strictly_cheaper (v n : Nat) (hv : 2 ≤ v) (hn : 0 < n) :
    v * (n * n) < (v * n) * (v * n) := by
  rw [umvp_global_equals_v_times_local]
  have hp : 0 < v * (n * n) := Nat.mul_pos (by omega) (Nat.mul_pos hn hn)
  have h1 : 1 * (v * (n * n)) < v * (v * (n * n)) := Nat.mul_lt_mul_of_pos_right (by omega) hp
  omega

theorem umvp_kernel : 8 * (256 * 256) < (8 * 256) * (8 * 256) := by
  decide

#print axioms umvp_global_equals_v_times_local
#print axioms umvp_local_strictly_cheaper
#print axioms umvp_kernel
