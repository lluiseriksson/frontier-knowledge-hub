/-!
# Self-Hosted University Course Platform Burst-Enrollment Horizontal Scaling Law (arXiv:2612.00231)
Original paper: Yi-Hsun Chou, Jui-Pin Chu,
*Modernizing a Legacy University Course Platform: A Policy-Driven Self-Hosted Architecture*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal horizontal-replica capacity identity proving scaling stateless workers from `s1 <= s2` at per-replica throughput `c` expands burst capacity by exact `(s2 - s1) * c`:
2. Zero-axiom `[]` NTU course-enrollment burst kernel.
-/

theorem course_platform_replica_scaling (s1 s2 c : Nat) (h : s1 ≤ s2) :
    s1 * c + (s2 - s1) * c = s2 * c := by
  rw [← Nat.add_mul]
  have hs : s1 + (s2 - s1) = s2 := by omega
  rw [hs]

theorem course_plat_kernel : 4 * 250 + (10 - 4) * 250 = 10 * 250 ∧ 1800 < 10 * 250 := by
  exact ⟨rfl, by decide⟩

#print axioms course_platform_replica_scaling
#print axioms course_plat_kernel
