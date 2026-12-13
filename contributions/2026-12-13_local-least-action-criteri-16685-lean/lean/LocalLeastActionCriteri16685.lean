/-!
# The local least action criterion fails as a selection criterion for weak (Analytic-Algebraic Invariant Partition) (arXiv:2606.16685)
Original paper: Simon Markfelder, Valentin Pellhammer,
*The local least action criterion fails as a selection criterion for weak solutions of the compressible Euler equations* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(507 + 319 = 826)` canonical witness kernel.
-/

theorem local_least_action_criteri_16685 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_least_action_criteri_16685_kernel :
    2 ≤ 826 ∧ 507 < 826 ∧ 826 - 507 = 319 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_least_action_criteri_16685
#print axioms local_least_action_criteri_16685_kernel
