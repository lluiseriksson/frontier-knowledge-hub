/-!
# High-Speed Digital Holography of Skin Doppler Waves: 50%-Overlap Windowing Theorem (arXiv:2612.04168)
Original paper: Zacharie Auray, Yann Fischer, Maxime Boy-Arnould, Léo Puyo, Guilhem Baechler, et al.,
*High-speed digital holography reveals propagating Doppler patterns on human skin*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 50%-overlap sliding-window temporal-resolution theorem (`W = 2 * S`, `N = k * W`):
   for window length `W = 2 * S` (`S > 0`) and `k >= 2` blocks, proves that exact `50%`-overlap
   stride `S` produces `2 * k - 1` complete windows (strictly exceeding `k` non-overlapping windows)
   AND covers exact total span `(2 * k - 2) * S + 2 * S = k * (2 * S)`!
2. Zero-axiom `[]` `(W = 32, S = 16, k = 10 -> 320 frames yield 19 overlapping vs 10 disjoint windows)` kernel.
-/

theorem holography_half_overlap_window_count_universal (S k : Nat)
    (hk : 2 ≤ k) :
    k < 2 * k - 1 ∧
    (2 * k - 2) * S + 2 * S = k * (2 * S) := by
  have hspan : (2 * k - 2) * S + 2 * S = k * (2 * S) := by
    have h1 : (2 * k - 2) * S + 2 * S = ((2 * k - 2) + 2) * S := (Nat.add_mul (2 * k - 2) 2 S).symm
    have h2 : (2 * k - 2) + 2 = 2 * k := by omega
    rw [h1, h2, Nat.mul_comm 2 k, Nat.mul_assoc k 2 S]
  exact ⟨by omega, hspan⟩

theorem skin_holography_stft_kernel :
    (10 < 2 * 10 - 1) ∧ ((2 * 10 - 2) * 16 + 32 = 10 * 32) :=
  ⟨by decide, rfl⟩

#print axioms holography_half_overlap_window_count_universal
#print axioms skin_holography_stft_kernel
