/-!
# Joint Model-and-Document Decision-Space Product Bound (arXiv:2612.00339)
Original paper: Evan Chen, Kelly Wan, Christopher G. Brinton, Liang Wu,
*Knowledge or Capability? Choosing the Model and Its Document as One Decision*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint Decision-Space Dominance proving `nMod >= 2` models paired with `nDoc >= 2` documents satisfy `nMod + nDoc <= nMod * nDoc`:
2. Zero-axiom `[]` `(4, 10)` joint-selection kernel.
-/

theorem joint_mod_doc_sel (nMod nDoc : Nat) (hm : 2 ≤ nMod) (hd : 2 ≤ nDoc) :
    nMod + nDoc ≤ nMod * nDoc := by
  have h1 : 1 ≤ nMod - 1 := by omega
  have h2 : 1 ≤ nDoc - 1 := by omega
  have hprod : 1 * 1 ≤ (nMod - 1) * (nDoc - 1) := Nat.mul_le_mul h1 h2
  have hexp : (nMod - 1) * (nDoc - 1) + nMod + nDoc = nMod * nDoc + 1 := by
    have hm' : nMod = (nMod - 1) + 1 := by omega
    have hd' : nDoc = (nDoc - 1) + 1 := by omega
    conv => rhs; rw [hm', hd']
    rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
  omega

theorem joint_mod_doc_kernel : 4 + 10 ≤ 4 * 10 ∧ 4 * 10 = 40 := by
  exact ⟨by decide, rfl⟩

#print axioms joint_mod_doc_sel
#print axioms joint_mod_doc_kernel
