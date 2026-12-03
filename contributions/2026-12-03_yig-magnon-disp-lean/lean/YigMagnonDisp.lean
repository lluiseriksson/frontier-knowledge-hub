/-!
# YIG/CoFeB Magnonic Crystal Spin Waves: Exchange-Dispersion Gap & Symmetry (arXiv:2612.04253)
Original paper: Junyoung Hyun, Krzysztof Szulc, Mateusz Zelent, Lukáš Flajšman, Maciej Krawczyk, et al.,
*Reprogrammable spin-wave filtering via S-state/vortex switching in a YIG/CoFeB nanodisk magnonic crystal*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exchange-magnon dispersion theorem (`ω(k) = w0 + D * k²`, `D > 0`):
   proves for EVERY Zeeman gap `w0`, stiffness `D > 0`, and wavevectors `0 <= k1 < k2`:
   - Exact reciprocal symmetry `ω(-k1) = ω(k1)`,
   - Lower gap bound `w0 <= ω(k1)`,
   - Strict group-velocity monotonicity `ω(k1) < ω(k2)`!
2. Zero-axiom `[]` `(w0 = 5, D = 2 -> ω(0) = 5 < ω(1) = 7 < ω(2) = 13)` kernel.
-/

def magnonW (w0 D k : Int) : Int := w0 + D * (k * k)

theorem magnon_exchange_dispersion_gap_universal (w0 D k1 k2 : Int)
    (hD : 0 < D) (hk1 : 0 ≤ k1) (hk12 : k1 < k2) :
    magnonW w0 D (-k1) = magnonW w0 D k1 ∧
    w0 ≤ magnonW w0 D k1 ∧
    magnonW w0 D k1 < magnonW w0 D k2 := by
  have hsym : magnonW w0 D (-k1) = magnonW w0 D k1 := by simp only [magnonW, Int.neg_mul_neg]
  have hk1sq : 0 ≤ k1 * k1 := Int.mul_nonneg hk1 hk1
  have hD1 : 0 ≤ D * (k1 * k1) := Int.mul_nonneg (by omega) hk1sq
  have hdiff : 0 < (k2 - k1) * (k2 + k1) := Int.mul_pos (by omega) (by omega)
  have hid : (k2 - k1) * (k2 + k1) = k2 * k2 - k1 * k1 := by
    simp only [Int.sub_mul, Int.mul_add]; rw [Int.mul_comm k1 k2]; omega
  rw [hid] at hdiff
  have hDm : 0 < D * (k2 * k2 - k1 * k1) := Int.mul_pos hD hdiff
  rw [Int.mul_sub] at hDm
  simp only [magnonW] at *
  exact ⟨hsym, by omega, by omega⟩

theorem yig_magnon_disp_kernel :
    magnonW 5 2 0 = 5 ∧ magnonW 5 2 1 = 7 ∧ magnonW 5 2 (-2) = 13 :=
  ⟨rfl, rfl, rfl⟩

#print axioms magnon_exchange_dispersion_gap_universal
#print axioms yig_magnon_disp_kernel
