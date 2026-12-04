/-!
# Business-Controllable Autoregressive Re-Ranking Slate Selection Bound (arXiv:2612.04447)
Original paper: Lele Chang, Chongwu Ruan, Kailun Zheng, Weiwei Zhang, Mingchen Cai, Jian Dong, Guanxing Zhang,
*Efficient Business-Controllable Autoregressive Re-ranking for Industrial Recommendation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Re-Ranking Candidate-Reduction Bound proving positive filtered candidates `nDrop >= 1` under `kSlate + nDrop = nCand` enforce `kSlate < nCand`:
2. Zero-axiom `[]` `(10, 90, 100)` AR-reranking kernel.
-/

theorem ar_rerank_ind (kSlate nDrop nCand : Nat)
    (hPart : kSlate + nDrop = nCand) (hPos : 1 ≤ nDrop) :
    kSlate < nCand := by
  omega

theorem ar_rerank_kernel : 10 + 90 = 100 ∧ 10 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms ar_rerank_ind
#print axioms ar_rerank_kernel
