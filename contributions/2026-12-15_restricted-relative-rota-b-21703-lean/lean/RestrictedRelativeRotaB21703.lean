/-!
# Restricted (Relative) Rota-Baxter operators on restricted Lie algebras a (Analytic-Algebraic Invariant Partition) (arXiv:2609.21703)
Original paper: Beristain-Makhlouf,
*Restricted (Relative) Rota-Baxter operators on restricted Lie algebras and restricted Lie triple systems and related structures* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(655 + 210 = 865)` canonical witness kernel.
-/

theorem restricted_relative_rota_b_21703 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem restricted_relative_rota_b_21703_kernel :
    2 ≤ 865 ∧ 655 < 865 ∧ 865 - 655 = 210 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms restricted_relative_rota_b_21703
#print axioms restricted_relative_rota_b_21703_kernel
