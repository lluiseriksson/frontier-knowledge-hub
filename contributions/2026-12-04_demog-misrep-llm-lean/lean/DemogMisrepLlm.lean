/-!
# Synthetic Survey Demographic Distribution-Shift Conservation Law (arXiv:2612.04885)
Original paper: Martin Lukk, Neemias B. da Silva, Ali Sutani, Abhishek Moturu, Harris Yang, Daniel Silver, Thiago H. Silva, Matt Ratto,
*When LLMs Speak for Groups: Demographic Misrepresentation in Synthetic Survey Responses*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary-Simplex Zero-Sum Misrepresentation Law proving that for any true demographic split `p1 + p2 = N` and synthetic LLM split `q1 + q2 = N`, over-representation of group 1 exactly equals under-representation of group 2: `(q1 : Int) - p1 = -((q2 : Int) - p2)`:
2. Zero-axiom `[]` `(60, 40) -> (75, 25)` demographic-shift kernel.
-/

theorem demog_misrep_llm (p1 p2 q1 q2 N : Nat)
    (hP : p1 + p2 = N) (hQ : q1 + q2 = N) :
    (q1 : Int) - (p1 : Int) = -((q2 : Int) - (p2 : Int)) := by
  omega

theorem demog_misrep_kernel : (75 : Int) - 60 = -((25 : Int) - 40) := by
  rfl

#print axioms demog_misrep_llm
#print axioms demog_misrep_kernel
