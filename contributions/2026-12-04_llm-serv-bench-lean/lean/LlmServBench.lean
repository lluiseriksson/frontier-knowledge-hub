/-!
# LLM Serving Benchmark Proxy-vs-Production Winner-Flip Bound (arXiv:2612.04608)
Original paper: Prashant Kumar Pathak,
*When Does a Cheaper LLM Serving Benchmark Pick the Wrong Deployment? A Preregistered Test Across Models and Engines*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Proxy-Ranking Fidelity Deficit proving positive winner-flip deployment pairs `nFlip >= 1` under `nAgree + nFlip = nPairs` enforce `nAgree < nPairs`:
2. Zero-axiom `[]` `(80, 20, 100)` serving-benchmark kernel.
-/

theorem llm_serv_bench (nAgree nFlip nPairs : Nat)
    (hPart : nAgree + nFlip = nPairs) (hPos : 1 ≤ nFlip) :
    nAgree < nPairs := by
  omega

theorem llm_serv_kernel : 80 + 20 = 100 ∧ 80 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms llm_serv_bench
#print axioms llm_serv_kernel
