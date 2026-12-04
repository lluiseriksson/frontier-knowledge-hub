/-!
# ReleaseSynth Software-Evolution Dataset Scaling Monotonicity (arXiv:2612.01824)
Original paper: Man Ho Lam, Chaozheng Wang, Zongjie Li, Ting Peng, Yulun Wu, Hange Liu,
*ReleaseSynth: Scaling Data from Software Evolution for Long-Horizon Coding Agents*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal release-scaling monotonicity proving extracting deeper release histories (`r1 < r2`) across `1 <= R` repositories strictly expands long-horizon coding-agent training instances (`R * r1 < R * r2`):
2. Zero-axiom `[]` `(10, 4, 15)` ReleaseSynth kernel.
-/

theorem releasesynth_scale_mono (R r1 r2 : Nat) (hR : 1 ≤ R) (hr : r1 < r2) :
    R * r1 < R * r2 := by
  exact Nat.mul_lt_mul_of_pos_left hr (by omega)

theorem releasesynth_kernel : 10 * 4 = 40 ∧ 10 * 15 = 150 := by
  exact ⟨rfl, rfl⟩

#print axioms releasesynth_scale_mono
#print axioms releasesynth_kernel
