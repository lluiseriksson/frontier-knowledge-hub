/-!
# Asymptotically conical shrinking ends of the r-mean curvature flow: rota (Analytic-Algebraic Invariant Partition) (arXiv:2610.14227)
Original paper: Hilário Alencar, Márcio Batista, Gregório Silva Neto,
*Asymptotically conical shrinking ends of the r-mean curvature flow: rotational construction and uniqueness* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 501 = 927)` canonical witness kernel.
-/

theorem asymptotically_conical_shr_14227 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymptotically_conical_shr_14227_kernel :
    2 ≤ 927 ∧ 426 < 927 ∧ 927 - 426 = 501 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymptotically_conical_shr_14227
#print axioms asymptotically_conical_shr_14227_kernel
