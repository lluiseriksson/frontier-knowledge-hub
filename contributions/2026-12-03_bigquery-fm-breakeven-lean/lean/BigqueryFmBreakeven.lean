/-!
# BigQuery Zero-Shot Foundation Model Query-Horizon Breakeven Criterion (arXiv:2612.03125)
Original paper: Haoming Chen, Qiang Hao, Xi Cheng, Haiyang Qi, Jenny Ortiz, Jiashang Liu,
*Supporting Time Series and Tabular Foundation Models in BigQuery*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal breakeven equivalence proving zero-shot SQL FM total time `n * tFm` beats task-specific train+serve time `tTrain + n * tSmall` IFF `n * (tFm - tSmall) < tTrain` (for `tSmall <= tFm`):
2. Zero-axiom `[]` BigQuery breakeven kernel.
-/

theorem bigquery_fm_breakeven_iff (n tTrain tSmall tFm : Nat) (hle : tSmall ≤ tFm) :
    n * tFm < tTrain + n * tSmall ↔ n * (tFm - tSmall) < tTrain := by
  have h1 : n * tSmall + n * (tFm - tSmall) = n * tFm := by
    rw [← Nat.mul_add]
    have hs : tSmall + (tFm - tSmall) = tFm := by omega
    rw [hs]
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem bigquery_fm_kernel : 50000 * 12 < 3600000 + 50000 * 2 := by
  decide

#print axioms bigquery_fm_breakeven_iff
#print axioms bigquery_fm_kernel
