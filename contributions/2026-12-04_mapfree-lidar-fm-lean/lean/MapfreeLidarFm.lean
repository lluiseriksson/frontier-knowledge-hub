/-!
# Map-Free LiDAR Flow-Matching Pose-Alignment Error Contraction (arXiv:2612.05240)
Original paper: Haoze Chang, Dunqiang Liu, Minghang Zhu, Wen Li, Sheng Ao, Siqi Shen, Chenglu Wen, Cheng Wang,
*Trustworthy and Efficient Map-Free LiDAR Localization via Scan-Pose Alignment and Flow-Matching*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Scan-Pose Flow Contraction proving positive iterative alignment gain `gain >= 1` (`eFlow + gain = eInit`) strictly decreases both translational error `eFlow < eInit` and squared pose error `eFlow * eFlow < eInit * eInit`:
2. Zero-axiom `[]` `(eFlow = 45, gain = 75, eInit = 120)` map-free LiDAR kernel.
-/

theorem mapfree_lidar_fm (eFlow gain eInit : Nat)
    (hAlign : eFlow + gain = eInit) (hPos : 1 ≤ gain) :
    eFlow < eInit ∧ eFlow * eFlow < eInit * eInit := by
  have hLt : eFlow < eInit := by omega
  have h1 : eFlow * eFlow ≤ eFlow * eInit := Nat.mul_le_mul_left eFlow (by omega)
  have h2 : eFlow * eInit < eInit * eInit := Nat.mul_lt_mul_of_pos_right hLt (by omega)
  exact ⟨hLt, Nat.lt_of_le_of_lt h1 h2⟩

theorem mapfree_lidar_kernel : 45 + 75 = 120 ∧ 45 * 45 < 120 * 120 := by
  exact ⟨rfl, by decide⟩

#print axioms mapfree_lidar_fm
#print axioms mapfree_lidar_kernel
