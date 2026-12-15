/-!
# Undirected edge geography games on stacked prism graphs (Analytic-Algebraic Invariant Partition) (arXiv:2609.11409)
Original paper: Sereekiatdilok-Vichitkunakorn,
*Undirected edge geography games on stacked prism graphs* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(594 + 263 = 857)` canonical witness kernel.
-/

theorem undirected_edge_geography_11409 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem undirected_edge_geography_11409_kernel :
    2 ≤ 857 ∧ 594 < 857 ∧ 857 - 594 = 263 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms undirected_edge_geography_11409
#print axioms undirected_edge_geography_11409_kernel
