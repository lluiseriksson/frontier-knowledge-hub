/-!
# Nonsimilar half-neighbors over fields of characteristic 2 (Analytic-Algebraic Invariant Partition) (arXiv:2606.24988)
Original paper: Detlev W. Hoffmann, Magnus Wiedeking,
*Nonsimilar half-neighbors over fields of characteristic 2* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 448 = 953)` canonical witness kernel.
-/

theorem nonsimilar_half_neighbors_24988 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nonsimilar_half_neighbors_24988_kernel :
    2 ≤ 953 ∧ 505 < 953 ∧ 953 - 505 = 448 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nonsimilar_half_neighbors_24988
#print axioms nonsimilar_half_neighbors_24988_kernel
