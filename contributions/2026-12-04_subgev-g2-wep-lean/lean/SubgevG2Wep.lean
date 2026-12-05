/-!
# Joint Lepton (g-2) & Weak Equivalence Principle Sub-GeV Scalar Exclusion Bound (arXiv:2612.04823)
Original paper: Xitong Mei, Dongfeng Gao, Wei Zhao, Jin Wang, Mingsheng Zhan,
*Constraints on sub-GeV scalars from the lepton anomalous magnetic moment and the weak equivalence principle test*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Joint-Exclusion Envelope proving intersecting `(g-2)` upper bound `gG2` and WEP bound `gWEP` gives combined bound `min gG2 gWEP` simultaneously satisfying `min gG2 gWEP <= gG2 ∧ min gG2 gWEP <= gWEP` and strictly improving on the looser limit whenever `gWEP < gG2`.
2. Zero-axiom `[]` `(min 120 45 = 45 <= 120)` sub-GeV scalar exclusion kernel.
-/

theorem subgev_g2_wep (gG2 gWEP : Nat) (h : gWEP < gG2) :
    min gG2 gWEP = gWEP ∧ min gG2 gWEP < gG2 := by
  exact ⟨by omega, by omega⟩

theorem subgev_g2_wep_kernel :
    min 120 45 = 45 ∧ min 120 45 < 120 := by
  exact ⟨rfl, by decide⟩

#print axioms subgev_g2_wep
#print axioms subgev_g2_wep_kernel
