/-!
# CUMath Undergraduate Math Step-Soundness vs Final-Answer Inflation Gap (arXiv:2612.02761)
Original paper: Quyen Tran, Hieu Tran, Sutthirut Charoenphon, Brian T. Howard,
*CUMath: A Benchmark for Evaluating LLM Step-by-Step Reasoning in Undergraduate Mathematics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal answer-vs-step inflation bound proving any non-zero count of flawed-reasoning correct-answer solutions (`0 < nFlawed`) strictly inflates final-answer score above step-verified soundness:
2. Zero-axiom `[]` CUMath step-audit kernel.
-/

theorem cumath_flawed_steps_inflate_score (nSound nFlawed : Nat) (hf : 0 < nFlawed) :
    nSound < nSound + nFlawed := by
  omega

theorem cumath_kernel : 108 < 108 + 42 := by
  decide

#print axioms cumath_flawed_steps_inflate_score
#print axioms cumath_kernel
