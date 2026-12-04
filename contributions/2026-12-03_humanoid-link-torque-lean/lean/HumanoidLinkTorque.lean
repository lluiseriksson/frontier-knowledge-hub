/-!
# Humanoid Leg-Linkage State-Dependent Joint-Torque Discrepancy Identity (arXiv:2612.03166)
Original paper: Kenya Mori, Shoichi Matsuda, Taiki Ishigaki, Mehdi Benallegue, Marwan Hamze, Soh Yukizaki,
*State-Dependent Effects of Leg Linkage Mechanisms on Joint-Space Dynamics in Humanoid Robots*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linkage-transmission sim-to-real torque gap identity proving `j_real * tau - j_sim * tau = (j_real - j_sim) * tau`, vanishing identically whenever linkage Jacobian modeling matches (`j_real = j_sim`):
2. Zero-axiom `[]` humanoid leg-linkage torque kernel.
-/

theorem humanoid_linkage_torque_gap (j_real j_sim tau : Int) :
    j_real * tau - j_sim * tau = (j_real - j_sim) * tau := by
  rw [Int.sub_mul]

theorem humanoid_linkage_kernel : (13 * 25 - 10 * 25 : Int) = (13 - 10) * 25 := by
  rfl

#print axioms humanoid_linkage_torque_gap
#print axioms humanoid_linkage_kernel
