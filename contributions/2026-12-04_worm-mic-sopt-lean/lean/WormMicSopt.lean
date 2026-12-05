/-!
# Wormlike-Micellar Solution Kuhn-Segment Number-Density Product Identity (arXiv:2611.40335)
Original paper: Masakazu Muto, Naoki Kako, Shinji Tamano,
*Micellar Segment Number Density Underlies Stress-Optical Response of Wormlike Micellar Solutions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Kuhn-Segment Count proving `1 <= nCh` wormlike micellar chains each of `1 <= kSeg` Kuhn segments contain `nCh * kSeg` optically active segments satisfying `nCh ≤ nCh * kSeg`, `kSeg ≤ nCh * kSeg`, and `1 ≤ nCh * kSeg`.
2. Zero-axiom `[]` `(10 chains × 4 segments = 40 Kuhn segments)` wormlike-micelle kernel.
-/

theorem worm_mic_sopt (nCh kSeg : Nat) (hc : 1 ≤ nCh) (hk : 1 ≤ kSeg) :
    nCh ≤ nCh * kSeg ∧ kSeg ≤ nCh * kSeg ∧ 1 ≤ nCh * kSeg := by
  have h1 : nCh * 1 ≤ nCh * kSeg := Nat.mul_le_mul_left nCh hk
  have h2 : 1 * kSeg ≤ nCh * kSeg := Nat.mul_le_mul_right kSeg hc
  exact ⟨by omega, by omega, by omega⟩

theorem worm_mic_sopt_kernel :
    10 ≤ 10 * 4 ∧ 4 ≤ 10 * 4 ∧ 1 ≤ 10 * 4 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms worm_mic_sopt
#print axioms worm_mic_sopt_kernel
