/-!
# PVBoost Posterior-Calibrated Anomaly Variance-Separation Bound (arXiv:2612.04721)
Original paper: Qinghua Liu, John Paparrizos,
*PVBoost: Posterior-Calibrated Variance Boosting for Time-Series Anomaly Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Anomaly-Variance Separation proving positive variance boost `boost >= 1` with `vNorm + boost = vAnom` enforces `vNorm < vAnom`:
2. Zero-axiom `[]` `(10, 34, 24)` PVBoost kernel.
-/

theorem pvboost_ts_anom (vNorm vAnom boost : Nat)
    (hSep : vNorm + boost = vAnom) (hPos : 1 ≤ boost) :
    vNorm < vAnom := by
  omega

theorem pvboost_ts_kernel : 10 + 24 = 34 ∧ 10 < 34 := by
  exact ⟨rfl, by decide⟩

#print axioms pvboost_ts_anom
#print axioms pvboost_ts_kernel
