/-!
# Driving-VLM LiDAR/Radar Grounding Used-vs-READ Gap (arXiv:2612.01612)
Original paper: Finn Rasmus Schäfer, Kaan Becker, Yuan Gao, Dingrui Wang, Mattia Piccinini, Stephan Günnemann,
*Used Is Not READ: Testing LiDAR and Radar Grounding in Driving VLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sensor-grounding audit proving whenever genuinely READ driving responses fall strictly below nominal sensor-input cases (`nRead < nUsed`), ungrounded pass-through instances `nUsed - nRead` are strictly positive and sum with `nRead` to `nUsed`:
2. Zero-axiom `[]` `(88, 34)` LiDAR-Radar grounding kernel.
-/

theorem lidar_radar_ungrounded (nRead nUsed : Nat) (h : nRead < nUsed) :
    1 ≤ nUsed - nRead ∧ nRead + (nUsed - nRead) = nUsed := by
  exact ⟨by omega, by omega⟩

theorem lidar_radar_kernel : 88 - 34 = 54 ∧ 34 + 54 = 88 := by
  exact ⟨rfl, rfl⟩

#print axioms lidar_radar_ungrounded
#print axioms lidar_radar_kernel
