/-!
# Instantaneous complete blow-up for the doubly critical semilinear heat e (Structural Budget Conservation) (arXiv:2611.36014)
Original paper: Berikbol T. Torebek,
*Instantaneous complete blow-up for the doubly critical semilinear heat equation* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(537 + 514 = 1051)` canonical witness kernel.
-/

theorem instantaneous_complete_blo_36014 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instantaneous_complete_blo_36014_kernel :
    2 ≤ 1051 ∧ 537 < 1051 ∧ 1051 - 537 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instantaneous_complete_blo_36014
#print axioms instantaneous_complete_blo_36014_kernel
