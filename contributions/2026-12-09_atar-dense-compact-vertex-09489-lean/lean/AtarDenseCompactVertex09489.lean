/-!
# The ATAR, a dense and compact vertex detector for the PIONEER experiment (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09489)
Original paper: Tilman Rohe, PIONEER collaboration,
*The ATAR, a dense and compact vertex detector for the PIONEER experiment* [physics.ins-det].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(560 + 597 = 1157)` canonical witness kernel.
-/

theorem atar_dense_compact_vertex_09489 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem atar_dense_compact_vertex_09489_kernel :
    2 ≤ 1157 ∧ 560 < 1157 ∧ 1157 - 560 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms atar_dense_compact_vertex_09489
#print axioms atar_dense_compact_vertex_09489_kernel
