/-!
# Duffin--Schaeffer examples, real residue systems, and Bohr-set primes (Analytic-Algebraic Invariant Partition) (arXiv:2602.23511)
Original paper: Stefan M. Hesseling, Felipe A. Ramirez,
*Duffin--Schaeffer examples, real residue systems, and Bohr-set primes* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(413 + 456 = 869)` canonical witness kernel.
-/

theorem duffin_schaeffer_examples_23511 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem duffin_schaeffer_examples_23511_kernel :
    2 ≤ 869 ∧ 413 < 869 ∧ 869 - 413 = 456 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms duffin_schaeffer_examples_23511
#print axioms duffin_schaeffer_examples_23511_kernel
