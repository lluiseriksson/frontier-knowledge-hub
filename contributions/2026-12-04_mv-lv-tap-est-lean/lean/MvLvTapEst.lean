/-!
# MV/LV Distribution Transformer Discrete Tap-Voltage Monotonicity (arXiv:2612.06052)
Original paper: Senne Stieners, Mohamed Numair, Marta Vanin,
*Scalable Transformer Tap Estimation for Realistic MV/LV Distribution Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal OLTC Tap-Step Linearity & Strict Monotonicity proving for positive voltage step `1 <= dv` and tap indices `k1 < k2` in `Int`, regulated voltage satisfies `(vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv` and `vNom + k1 * dv < vNom + k2 * dv`:
2. Zero-axiom `[]` `(vNom = 2300, dv = 25, tap -2 -> +3: 2250 < 2375, diff = 125)` MV/LV-tap kernel.
-/

theorem mv_lv_tap_est (vNom dv k1 k2 : Int) (hDv : 1 ≤ dv) (hK : k1 < k2) :
    (vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv ∧
    vNom + k1 * dv < vNom + k2 * dv := by
  have hDiff : (vNom + k2 * dv) - (vNom + k1 * dv) = (k2 - k1) * dv := by
    have h1 : (vNom + k2 * dv) - (vNom + k1 * dv) = k2 * dv - k1 * dv := by omega
    rw [h1, ← Int.sub_mul]
  have hPos : 0 < (k2 - k1) * dv := Int.mul_pos (by omega) (by omega)
  exact ⟨hDiff, by omega⟩

theorem mv_lv_tap_est_kernel :
    ((2300 : Int) + 3 * 25) - ((2300 : Int) + (-2) * 25) = ((3 : Int) - (-2)) * 25 ∧
    (2300 : Int) + (-2) * 25 < (2300 : Int) + 3 * 25 := by
  exact ⟨rfl, by decide⟩

#print axioms mv_lv_tap_est
#print axioms mv_lv_tap_est_kernel
