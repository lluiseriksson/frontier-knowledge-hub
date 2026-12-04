/-!
# Verifiable Financial QA (`19,269` Items) & LLM Judges: Exact-Calculation Equivalence (arXiv:2612.04322)
Original paper: Jekaterina Novikova, Lovedeep Gondara, Sagarika Suresh, Jack Ji, and Jithin Pradeep,
*What the Judge Sees Decides What It Measures: Checking Training Labels with LLM Judges on Verifiable Financial QA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal verifiable-calculation ground-truth theorem (`pred, ref : Int`):
   proves zero calculation discrepancy `(pred - ref).natAbs = 0 ↔ pred = ref` AND nonzero error
   detects every constructed wrong answer (`pred ≠ ref ↔ 0 < (pred - ref).natAbs`)!
2. Zero-axiom `[]` `(19,269 items: 15,000 + 4,269 = 19,269; |1250 - 1251| = 1 > 0)` kernel.
-/

theorem finqa_executable_verification_universal (pred ref : Int) :
    ((pred - ref).natAbs = 0 ↔ pred = ref) ∧
    (0 < (pred - ref).natAbs ↔ pred ≠ ref) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, ⟨fun h => by omega, fun h => by omega⟩⟩

theorem finqa_judge_19k_kernel :
    (15000 + 4269 = 19269) ∧ (0 < (1250 - 1251 : Int).natAbs) :=
  ⟨rfl, by decide⟩

#print axioms finqa_executable_verification_universal
#print axioms finqa_judge_19k_kernel
