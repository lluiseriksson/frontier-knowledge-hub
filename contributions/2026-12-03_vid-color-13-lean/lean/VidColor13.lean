/-!
# Video-Colorization 13-Method Pairwise-Comparison Tournament Scaling (arXiv:2612.02608)
Original paper: Sergey Muravlev, Sergey Lavrushkin, David Chikovani, Dmitriy Vatolin,
*A Comprehensive Benchmark for Evaluating Video Colorization and Color Propagation Methods*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal benchmark-pair expansion proving adding one new colorization algorithm to an `n`-method suite adds exact `2 * n` ordered head-to-head matchups (`(n + 1) * n = n * (n - 1) + 2 * n` for `1 <= n`):
2. Zero-axiom `[]` 13-method (`13 * 12 = 156`, `78` pairs) colorization kernel.
-/

theorem vid_color_pair_step (n : Nat) (hn : 1 ≤ n) :
    (n + 1) * n = n * (n - 1) + 2 * n := by
  have h1 : n * (n - 1) + n = n * n := by
    calc n * (n - 1) + n = n * (n - 1) + n * 1 := by rw [Nat.mul_one]
      _ = n * ((n - 1) + 1) := (Nat.mul_add n (n - 1) 1).symm
      _ = n * n := by
        have hs : (n - 1) + 1 = n := by omega
        rw [hs]
  have h2 : (n + 1) * n = n * n + n := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

theorem vid_color_13_kernel : 13 * 12 = 156 ∧ 2 * 78 = 156 := by
  exact ⟨rfl, rfl⟩

#print axioms vid_color_pair_step
#print axioms vid_color_13_kernel
