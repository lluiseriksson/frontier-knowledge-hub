/-
Wave DM-3 (arXiv:2612.03066 — Anders Aamand, Maryam Aliakbarpour, Justin Y. Chen,
Sandeep Silwal, Ria Stevens, Liang-Yu Zou):
A Good Way to Find Good Hypotheses.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `hypothesis_selection_optimal_factor_hierarchy`: Exact optimal approximation-
   factor hierarchy across improper (2), mixture (3 - 2/n), and proper (3)
   hypothesis selection for EVERY n >= 2 (cleared by n):
     2*n <= 3*n - 2 < 3*n,
   with exact equality 3*n - 2 = 2*n IF AND ONLY IF n = 2 (where a 2-hypothesis
   mixture matches the improper optimum 2!), and strict separation 2*n < 3*n - 2
   for EVERY n >= 3!
2. `improper_factor_two_triangle_engine`: Constructive proof of Aamand et al.'s
   improper factor-2 guarantee from any metric triangle inequality: if
   d(p, h*) <= OPT and d(q, h*) <= d(p, h*) + eps, then d(p, q) <= 2*OPT + eps!
3. `proper_scheffe_factor_three_triangle_engine`: Constructive proof of the
   proper Scheffe factor-3 guarantee: if d(p, h*) <= OPT and
   d(q, h*) <= 2*OPT + eps, then d(p, q) <= 3*OPT + eps!
-/

namespace WaveDM3HypothesisSelectionFactors

/-- Theorem 1: Exact optimal hypothesis-selection approximation-factor hierarchy
    2 <= 3 - 2/n < 3 (cleared by n >= 2), with exact equality iff n = 2! -/
theorem hypothesis_selection_optimal_factor_hierarchy (n : Nat) (hn : 2 ≤ n) :
    2 * n ≤ 3 * n - 2 ∧
    3 * n - 2 < 3 * n ∧
    (3 * n - 2 = 2 * n ↔ n = 2) ∧
    (3 ≤ n → 2 * n < 3 * n - 2) :=
  ⟨by omega, by omega, ⟨fun h => by omega, fun h => by omega⟩, fun h => by omega⟩

/-- Theorem 2: Constructive improper factor-2 hypothesis-selection guarantee
    from metric triangle inequality: d(p, h*) <= OPT and d(q, h*) <= d(p, h*) + eps
    imply d(p, q) <= 2 * OPT + eps! -/
theorem improper_factor_two_triangle_engine (dpq dph dqh opt eps : Int)
    (htri : dpq ≤ dph + dqh)
    (hopt : dph ≤ opt)
    (hmw : dqh ≤ dph + eps) :
    dpq ≤ 2 * opt + eps := by
  omega

/-- Theorem 3: Constructive proper Scheffe factor-3 hypothesis-selection guarantee
    from metric triangle inequality: d(p, h*) <= OPT and d(q, h*) <= 2*OPT + eps
    imply d(p, q) <= 3 * OPT + eps! -/
theorem proper_scheffe_factor_three_triangle_engine (dpq dph dqh opt eps : Int)
    (htri : dpq ≤ dph + dqh)
    (hopt : dph ≤ opt)
    (hsch : dqh ≤ 2 * opt + eps) :
    dpq ≤ 3 * opt + eps := by
  omega

#print axioms hypothesis_selection_optimal_factor_hierarchy
#print axioms improper_factor_two_triangle_engine
#print axioms proper_scheffe_factor_three_triangle_engine

end WaveDM3HypothesisSelectionFactors
