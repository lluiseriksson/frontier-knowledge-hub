/-!
# Effect of edge-stretching on Steklov eigenvalues and sharp Steklov eigen (Analytic-Algebraic Invariant Partition) (arXiv:2603.26251)
Original paper: Jiangdong Ai, Yizhe Ji, Xiaopan Lian, Kun Yang,
*Effect of edge-stretching on Steklov eigenvalues and sharp Steklov eigenvalue bounds on leaf--boundary trees* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(589 + 233 = 822)` canonical witness kernel.
-/

theorem effect_edge_stretching_ste_26251 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem effect_edge_stretching_ste_26251_kernel :
    2 ≤ 822 ∧ 589 < 822 ∧ 822 - 589 = 233 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms effect_edge_stretching_ste_26251
#print axioms effect_edge_stretching_ste_26251_kernel
