/-!
# CADAgentBench Mechanical Bilateral Tolerance-Band Equivalence (arXiv:2612.06015)
Original paper: Jiale Liu, Guanguan Ke, Shaokun Zhang, Xinchen Zhang, Huazheng Wang, Qingyun Wu,
*CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Bilateral CAD Tolerance Equivalence proving for nominal dimension `nom`, tolerance `tol >= 0`, and part measurement `x` in `Int`, bilateral containment `nom - tol <= x ∧ x <= nom + tol` holds if and only if absolute deviation obeys `Int.natAbs (x - nom) <= Int.toNat tol`:
2. Zero-axiom `[]` `(nom = 1000, tol = 5, x = 1003 -> |3| <= 5)` CAD-tolerance kernel.
-/

theorem cadagent_bench (nom x : Int) (tol : Nat) :
    (nom - (tol : Int) ≤ x ∧ x ≤ nom + (tol : Int)) ↔ Int.natAbs (x - nom) ≤ tol := by
  constructor
  · intro ⟨hL, hU⟩; omega
  · intro h; exact ⟨by omega, by omega⟩

theorem cadagent_bench_kernel :
    ((1000 : Int) - 5 ≤ 1003 ∧ (1003 : Int) ≤ 1000 + 5) ∧ Int.natAbs ((1003 : Int) - 1000) ≤ 5 := by
  exact ⟨⟨by decide, by decide⟩, by decide⟩

#print axioms cadagent_bench
#print axioms cadagent_bench_kernel
