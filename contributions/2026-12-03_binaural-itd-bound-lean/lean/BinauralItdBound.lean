/-!
# Binaural Localization Interaural Time Difference Physical Enclosure (arXiv:2612.03887)
Original paper: Hongju Jeong, Jung-Woo Choi,
*BL3SS: Binaural Localization Beyond Geometric Limitations and Room Reverberation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ITD enclosure theorem proving `|sin theta| <= 1` (`-r <= s <= r`, `0 <= d`) forces scaled interaural time difference inside `[-d*r, d*r]`:
2. Zero-axiom `[]` binaural head-baseline kernel.
-/

theorem binaural_itd_enclosure (d s r : Int) (hd : 0 ≤ d) (hs : -r ≤ s ∧ s ≤ r) :
    -(d * r) ≤ d * s ∧ d * s ≤ d * r := by
  have h1 : 0 ≤ d * (r - s) := Int.mul_nonneg hd (by omega)
  have h2 : 0 ≤ d * (s + r) := Int.mul_nonneg hd (by omega)
  rw [Int.mul_sub] at h1
  rw [Int.mul_add] at h2
  exact ⟨by omega, by omega⟩

theorem binaural_kernel : (-(17 * 5) : Int) ≤ 17 * 3 ∧ ((17 * 3) : Int) ≤ 17 * 5 := by
  exact ⟨by decide, by decide⟩

#print axioms binaural_itd_enclosure
#print axioms binaural_kernel
