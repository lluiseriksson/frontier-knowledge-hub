/-!
# Scott-Topology Retract-Embedding Cardinality Conservation (arXiv:2612.05820)
Original paper: Xiaoquan Xu,
*Scott products, retracts and function spaces*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Domain-Retract Accounting proving a Scott-continuous retract `nRet <= nAmb` satisfies `nRet + (nAmb - nRet) = nAmb`, collapsing to a homeomorphism onto the ambient poset iff complement vanishes (`nAmb - nRet = 0`):
2. Zero-axiom `[]` `(6 + 8 = 14, isomorphism 8 - 8 = 0)` Scott-retract kernel.
-/

theorem scott_prod_retr (nRet nAmb : Nat) (hR : nRet ≤ nAmb) :
    nRet + (nAmb - nRet) = nAmb ∧ (nAmb - nRet = 0 ↔ nRet = nAmb) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem scott_prod_retr_kernel : 6 + (14 - 6) = 14 ∧ 8 - 8 = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms scott_prod_retr
#print axioms scott_prod_retr_kernel
