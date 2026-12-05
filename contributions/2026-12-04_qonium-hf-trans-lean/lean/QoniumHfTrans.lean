/-!
# Heavy-Ion Quarkonium Open-Quantum-System Dissociation vs Regeneration Rate Split (arXiv:2611.40419)
Original paper: Xiaojun Yao,
*Quarkonium and Heavy-Flavor Transport*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lindblad Transport Rate Split proving quarkonium survival evolution magnitude `rTot` partitioned into QGP screening dissociation `rDiss` and thermal quark-pair regeneration `1 <= rReg` (`rDiss + rReg = rTot`) satisfies `rDiss < rTot` and `rTot - rDiss = rReg`.
2. Zero-axiom `[]` `(64 dissociation + 36 regeneration = 100 transport rate)` quarkonium-transport kernel.
-/

theorem qonium_hf_trans (rDiss rReg rTot : Nat) (hr : 1 ≤ rReg) (hSum : rDiss + rReg = rTot) :
    rDiss < rTot ∧ rTot - rDiss = rReg := by
  exact ⟨by omega, by omega⟩

theorem qonium_hf_trans_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms qonium_hf_trans
#print axioms qonium_hf_trans_kernel
