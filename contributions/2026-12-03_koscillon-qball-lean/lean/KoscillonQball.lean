/-!
# `K`-Oscillons from `Q`-Balls: Coleman Absolute-Stability Threshold (arXiv:2612.00387)
Original paper: E. da Hora, L. Pereira, and Fabiano C. Simas,
*`K`-oscillons from `Q`-balls*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal thin-wall `Q`-ball Coleman absolute-stability equivalence theorem:
   for meson mass `m > w0`, surface energy `s > 0`, and charge `Q = k^3` (`k > 0`), proves
   `w0 * k^3 + s * k^2 < m * k^3 ↔ s < (m - w0) * k`
   (certifying that above the critical charge `k > s / (m - w0)`, the `Q`-ball is strictly
   energetically forbidden from decaying into `Q` free quanta!).
2. Zero-axiom `[]` `(m=3, w0=2, s=4: k=4 -> tie 192 = 192; k=5 -> bound 350 < 375)` kernel.
-/

theorem qball_coleman_stability_threshold_iff_universal (m w0 s k : Int)
    (hk : 0 < k) :
    (m * (k * k * k) - (w0 * (k * k * k) + s * (k * k)) = ((m - w0) * k - s) * (k * k)) ∧
    (w0 * (k * k * k) + s * (k * k) < m * (k * k * k) ↔ s < (m - w0) * k) := by
  have hid : m * (k * k * k) - (w0 * (k * k * k) + s * (k * k)) = ((m - w0) * k - s) * (k * k) := by
    have h1 : m * (k * k * k) = (m * k) * (k * k) := by
      rw [Int.mul_assoc m k (k * k), ← Int.mul_assoc k k k]
    have h2 : w0 * (k * k * k) = (w0 * k) * (k * k) := by
      rw [Int.mul_assoc w0 k (k * k), ← Int.mul_assoc k k k]
    simp only [Int.sub_mul]
    rw [h1, h2]; omega
  have hk2 : 0 < k * k := Int.mul_pos hk hk
  have hiff : w0 * (k * k * k) + s * (k * k) < m * (k * k * k) ↔ s < (m - w0) * k := by
    refine ⟨?_, fun h => ?_⟩
    · intro hlt
      have hpos : 0 < ((m - w0) * k - s) * (k * k) := by omega
      match Int.decLt s ((m - w0) * k) with
      | isTrue h => exact h
      | isFalse hnot =>
          have hle : 0 ≤ s - (m - w0) * k := by omega
          have hnn : 0 ≤ (s - (m - w0) * k) * (k * k) := Int.mul_nonneg hle (by omega)
          have hneg : ((m - w0) * k - s) * (k * k) = -((s - (m - w0) * k) * (k * k)) := by
            rw [← Int.neg_mul]
            have hs : -(s - (m - w0) * k) = (m - w0) * k - s := by omega
            rw [hs]
          omega
    · have hpos : 0 < ((m - w0) * k - s) * (k * k) := Int.mul_pos (by omega) hk2
      omega
  exact ⟨hid, hiff⟩

theorem koscillon_qball_kernel :
    ((2 * 125 + 4 * 25 : Int) < 3 * 125) ∧ ((2 * 64 + 4 * 16 : Int) = 3 * 64) :=
  ⟨by decide, rfl⟩

#print axioms qball_coleman_stability_threshold_iff_universal
#print axioms koscillon_qball_kernel
