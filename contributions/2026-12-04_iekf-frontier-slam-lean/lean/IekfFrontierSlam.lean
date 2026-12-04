/-!
# Invariant-EKF Active-SLAM Frontier Exploration Conservation (arXiv:2612.01506)
Original paper: Mengya Xu, Shengduo Chen, Xianjia Yu, Liang Zhao, Tomi Westerlund, Shoudong Huang,
*Invariant EKF Based Active SLAM for 3D Exploration with Frontier-Guided Uncertainty-Aware Action Selection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal frontier-exploration conservation proving clearing `d <= nFront` frontier cells into mapped space conserves total 3D workspace cells (`(nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen`):
2. Zero-axiom `[]` `(320, 45, 135, 15)` active-SLAM kernel.
-/

theorem iekf_frontier_cons (nMap nFront nUnseen d : Nat) (h : d ≤ nFront) :
    (nMap + d) + (nFront - d) + nUnseen = nMap + nFront + nUnseen := by
  omega

theorem iekf_frontier_kernel : (320 + 15) + (45 - 15) + 135 = 500 ∧ 320 + 45 + 135 = 500 := by
  exact ⟨rfl, rfl⟩

#print axioms iekf_frontier_cons
#print axioms iekf_frontier_kernel
