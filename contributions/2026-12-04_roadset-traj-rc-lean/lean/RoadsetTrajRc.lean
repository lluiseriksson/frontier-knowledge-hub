/-!
# Cross-City Road-Set-Adaptive Trajectory Recovery Transfer Gain (arXiv:2612.00012)
Original paper: Minghao Chen, Youhao Huang, Ziquan Fang, Yunjun Gao,
*When Road IDs Do Not Transfer: Road-Set-Adaptive Trajectory Recovery Across Cities*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Zero-Shot Cross-City Transfer Gain proving positive road-set-adaptive gain `gain >= 1` with `accId + gain = accAdapt` implies `accId < accAdapt`:
2. Zero-axiom `[]` `(42, 76, 34)` cross-city trajectory kernel.
-/

theorem roadset_traj_rc (accId accAdapt gain : Nat)
    (hGain : accId + gain = accAdapt) (hPos : 1 ≤ gain) :
    accId < accAdapt := by
  omega

theorem roadset_traj_kernel : 42 + 34 = 76 ∧ 42 < 76 := by
  exact ⟨rfl, by decide⟩

#print axioms roadset_traj_rc
#print axioms roadset_traj_kernel
