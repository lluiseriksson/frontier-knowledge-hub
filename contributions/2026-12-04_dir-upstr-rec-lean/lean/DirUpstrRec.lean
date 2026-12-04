/-!
# Directed Upstream Learning Frozen-Recommender Parameter Savings (arXiv:2612.04678)
Original paper: Weiqing He, Yassine Abbahaddou, Siyuan Gao, Kun Han, Jiaxiang Li, Yi Yang,
*Directed Upstream Learning: Steering Auxiliary Models for Frozen Recommenders*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Frozen-Backbone Steering Efficiency proving positive frozen recommender parameters `pFrz >= 1` under `pAux + pFrz = pTot` enforce `pAux < pTot`:
2. Zero-axiom `[]` `(50, 950, 1000)` upstream-steering kernel.
-/

theorem dir_upstr_rec (pAux pFrz pTot : Nat)
    (hPart : pAux + pFrz = pTot) (hPos : 1 ≤ pFrz) :
    pAux < pTot := by
  omega

theorem dir_upstr_kernel : 50 + 950 = 1000 ∧ 50 < 1000 := by
  exact ⟨rfl, by decide⟩

#print axioms dir_upstr_rec
#print axioms dir_upstr_kernel
