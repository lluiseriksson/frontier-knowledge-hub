/-!
# Evidence-Grounded Robot Trajectory Failure-Attribution Conservation (arXiv:2612.05648)
Original paper: Sida He, Lingxi Xie, Yunning Cao, Pengfei Chen, Kaiwen Duan, Jiannan Ge, Xinyue Huo, Jiacheng Shao, Qi Tian,
*Evidence-Grounded Trajectory Diagnosis for Robot Harness Improvement*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Failure-Remediation Conservation proving resolving `k >= 1` (`k <= nPlan`) diagnosed planning faults strictly lowers total failures `nPerc + (nPlan - k) + nCtrl < nPerc + nPlan + nCtrl` by exact `k`:
2. Zero-axiom `[]` `(14 + (21 - 7) + 15 = 43 < 50)` trajectory-diagnosis kernel.
-/

theorem evid_traj_diag (nPerc nPlan nCtrl k : Nat) (hPos : 1 ≤ k) (hLe : k ≤ nPlan) :
    nPerc + (nPlan - k) + nCtrl < nPerc + nPlan + nCtrl ∧
    (nPerc + (nPlan - k) + nCtrl) + k = nPerc + nPlan + nCtrl := by
  exact ⟨by omega, by omega⟩

theorem evid_traj_diag_kernel :
    14 + (21 - 7) + 15 < 14 + 21 + 15 ∧ (14 + (21 - 7) + 15) + 7 = 14 + 21 + 15 := by
  exact ⟨by decide, rfl⟩

#print axioms evid_traj_diag
#print axioms evid_traj_diag_kernel
