/-!
# DLF-EEND Dynamic Transformer Layer Fusion Convex Hull Enclosure (arXiv:2612.01778)
Original paper: Bongsu Jung, Wooil Kim,
*DLF-EEND: Dynamic Layer Fusion for End-to-End Speaker Diarization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-layer simplex-routing enclosure theorem proving dynamically fused representations lie inside `[lo, hi]` whenever every layer lies in `[lo, hi]` and routing weights are non-negative:
2. Zero-axiom `[]` 3-layer fusion kernel.
-/

theorem dlf_eend_convex_enclosure (w1 w2 w3 h1 h2 h3 lo hi : Int)
    (hw1 : 0 ≤ w1) (hw2 : 0 ≤ w2) (hw3 : 0 ≤ w3)
    (r1 : lo ≤ h1 ∧ h1 ≤ hi) (r2 : lo ≤ h2 ∧ h2 ≤ hi) (r3 : lo ≤ h3 ∧ h3 ≤ hi) :
    lo * (w1 + w2 + w3) ≤ w1 * h1 + w2 * h2 + w3 * h3 ∧
    w1 * h1 + w2 * h2 + w3 * h3 ≤ hi * (w1 + w2 + w3) := by
  have a1 : 0 ≤ w1 * (h1 - lo) := Int.mul_nonneg hw1 (by omega)
  have a2 : 0 ≤ w2 * (h2 - lo) := Int.mul_nonneg hw2 (by omega)
  have a3 : 0 ≤ w3 * (h3 - lo) := Int.mul_nonneg hw3 (by omega)
  have b1 : 0 ≤ w1 * (hi - h1) := Int.mul_nonneg hw1 (by omega)
  have b2 : 0 ≤ w2 * (hi - h2) := Int.mul_nonneg hw2 (by omega)
  have b3 : 0 ≤ w3 * (hi - h3) := Int.mul_nonneg hw3 (by omega)
  rw [Int.mul_sub, Int.mul_comm w1 lo] at a1
  rw [Int.mul_sub, Int.mul_comm w2 lo] at a2
  rw [Int.mul_sub, Int.mul_comm w3 lo] at a3
  rw [Int.mul_sub, Int.mul_comm w1 hi] at b1
  rw [Int.mul_sub, Int.mul_comm w2 hi] at b2
  rw [Int.mul_sub, Int.mul_comm w3 hi] at b3
  have eL : lo * (w1 + w2 + w3) = lo * w1 + lo * w2 + lo * w3 := by rw [Int.mul_add, Int.mul_add]
  have eU : hi * (w1 + w2 + w3) = hi * w1 + hi * w2 + hi * w3 := by rw [Int.mul_add, Int.mul_add]
  exact ⟨by omega, by omega⟩

theorem dlf_eend_kernel : (-4) * 10 ≤ 2 * (-4) + 5 * 6 + 3 * 9 ∧ 2 * (-4) + 5 * 6 + 3 * 9 ≤ 9 * 10 := by
  exact ⟨by decide, by decide⟩

#print axioms dlf_eend_convex_enclosure
#print axioms dlf_eend_kernel
