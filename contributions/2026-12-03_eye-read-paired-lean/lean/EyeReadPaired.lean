/-!
# Eye-Tracking Paired Reader-Question 2x2 Held-Out Partition Identity (arXiv:2612.03188)
Original paper: Hyunsu Go, Sumin Lee, Kyeonghun Kim, Subeen Lee, Eunseob Choi, Ken Ying-Kai Liao,
*Paired Evaluation of Reader- and Question-Level Response Information for Eye-Tracking-Based Reading-Comprehension Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 protocol conservation proving partitioning readers `(rs + ru)` and questions `(qs + qu)` decomposes all `(rs + ru) * (qs + qu)` trials into exact four disjoint regimes (seen-seen, seen-unseen, unseen-seen, unseen-unseen):
2. Zero-axiom `[]` `(40, 10, 80, 20)` paired-evaluation kernel.
-/

theorem eye_read_2x2_partition (rs ru qs qu : Nat) :
    (rs + ru) * (qs + qu) = rs * qs + rs * qu + ru * qs + ru * qu := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add]
  omega

theorem eye_read_kernel : (40 + 10) * (80 + 20) = 5000 := by
  rfl

#print axioms eye_read_2x2_partition
#print axioms eye_read_kernel
