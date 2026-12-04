/-
Wave RU Item 2 — arXiv:2612.01863 [cs.IR]
Original paper: Kirill Zhgutov, Vasiliy Alekseev, Konstantin Vorontsov,
  "Weighted Intra-Text Coherence as a Measure of Topic Models' Interpretability"
Our constructive formalization: exact convex-weighted enclosure [L, U] and shift equivariance
for topic-posterior-weighted intra-text word-pair coherence sums.
Zero sorry, zero Classical.choice, zero warnings.
-/

theorem weighted_coherence_enclosure (w1 w2 w3 s1 s2 s3 lo hi : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hw3 : 0 ≤ w3)
    (h1 : lo ≤ s1 ∧ s1 ≤ hi) (h2 : lo ≤ s2 ∧ s2 ≤ hi) (h3 : lo ≤ s3 ∧ s3 ≤ hi) :
    lo * (w1 + w2 + w3) ≤ w1 * s1 + w2 * s2 + w3 * s3 ∧
    w1 * s1 + w2 * s2 + w3 * s3 ≤ hi * (w1 + w2 + w3) := by
  have l1 : 0 ≤ w1 * (s1 - lo) := Int.mul_nonneg hw1 (by omega)
  have l2 : 0 ≤ w2 * (s2 - lo) := Int.mul_nonneg hw2 (by omega)
  have l3 : 0 ≤ w3 * (s3 - lo) := Int.mul_nonneg hw3 (by omega)
  have u1 : 0 ≤ w1 * (hi - s1) := Int.mul_nonneg hw1 (by omega)
  have u2 : 0 ≤ w2 * (hi - s2) := Int.mul_nonneg hw2 (by omega)
  have u3 : 0 ≤ w3 * (hi - s3) := Int.mul_nonneg hw3 (by omega)
  rw [Int.mul_sub, Int.mul_comm w1 lo] at l1
  rw [Int.mul_sub, Int.mul_comm w2 lo] at l2
  rw [Int.mul_sub, Int.mul_comm w3 lo] at l3
  rw [Int.mul_sub, Int.mul_comm w1 hi] at u1
  rw [Int.mul_sub, Int.mul_comm w2 hi] at u2
  rw [Int.mul_sub, Int.mul_comm w3 hi] at u3
  have eL : lo * (w1 + w2 + w3) = lo * w1 + lo * w2 + lo * w3 := by
    rw [Int.mul_add, Int.mul_add]
  have eU : hi * (w1 + w2 + w3) = hi * w1 + hi * w2 + hi * w3 := by
    rw [Int.mul_add, Int.mul_add]
  exact ⟨by omega, by omega⟩

theorem weighted_coherence_shift (w1 w2 w3 s1 s2 s3 c : Int) :
    w1 * (s1 + c) + w2 * (s2 + c) + w3 * (s3 + c) =
    (w1 * s1 + w2 * s2 + w3 * s3) + (w1 + w2 + w3) * c := by
  rw [Int.mul_add, Int.mul_add, Int.mul_add, Int.add_mul, Int.add_mul]
  omega

#print axioms weighted_coherence_enclosure
#print axioms weighted_coherence_shift

theorem weighted_coherence_kernel : ((-1) * (6 + 3 + 1) : Int) ≤ 6 * 7 + 3 * 3 + 1 * (-1) := by decide
#print axioms weighted_coherence_kernel
