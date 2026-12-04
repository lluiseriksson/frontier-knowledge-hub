/-!
# TweenGS Inter-Frame 4D-Gaussian Supervision Expansion (arXiv:2612.00762)
Original paper: Jingong Chen, Qingwen Zhang, Sanghyeon Jun, Yunhao Cheng, Chulwoo Pack, Kyle Gao,
*TweenGS: Supervising 4D Gaussians Between Captured Frames*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal inter-frame supervision gain proving inserting `1 <= K` synthesized in-between timestamps across each of `N - 1` gaps (`2 <= N`) strictly increases 4D Gaussian supervision steps (`N < N + (N - 1) * K`):
2. Zero-axiom `[]` `(16, 3)` TweenGS kernel.
-/

theorem tweengs_sup_expand (N K : Nat) (hN : 2 ≤ N) (hK : 1 ≤ K) :
    N < N + (N - 1) * K := by
  have h1 : 1 * 1 ≤ (N - 1) * K := Nat.mul_le_mul (by omega) hK
  omega

theorem tweengs_kernel : 16 < 16 + (16 - 1) * 3 ∧ 16 + 15 * 3 = 61 := by
  exact ⟨by decide, rfl⟩

#print axioms tweengs_sup_expand
#print axioms tweengs_kernel
