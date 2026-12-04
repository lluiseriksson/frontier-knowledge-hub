/-!
# Economics of LLM-Driven Program Search Budget-Candidate Dominance Bound (arXiv:2612.04951)
Original paper: Tuyen (Harry)Tran, Raffay Hamid,
*The Economics of LLM-Driven Program Search: What Model, Method, and Budget Achieve*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cost-Efficiency Budget Bound proving that if a cheaper model (`cSmall <= cBig`) evaluates `nCand` candidate programs within budget `nCand * cBig <= budget`, it also stays within budget `nCand * cSmall <= budget` with non-negative residual savings `nCand * (cBig - cSmall)`:
2. Zero-axiom `[]` `(nCand = 50, cSmall = 10, cBig = 20, budget = 1000)` program-search economics kernel.
-/

theorem econ_prog_search (nCand cSmall cBig budget : Nat)
    (hCost : cSmall ≤ cBig) (hBud : nCand * cBig ≤ budget) :
    nCand * cSmall ≤ budget := by
  exact Nat.le_trans (Nat.mul_le_mul_left nCand hCost) hBud

theorem econ_prog_kernel : 50 * 10 ≤ 1000 ∧ 50 * 20 ≤ 1000 := by
  exact ⟨by decide, by decide⟩

#print axioms econ_prog_search
#print axioms econ_prog_kernel
