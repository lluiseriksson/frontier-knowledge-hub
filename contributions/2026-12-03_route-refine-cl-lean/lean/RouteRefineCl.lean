/-!
# Route-then-Refine Few-Shot Continual VLM Sequential-Task Sample Accounting (arXiv:2612.03260)
Original paper: Sungho Jeon, Myeongjae Jeon,
*Route-then-Refine: Decoupling Routing from Adaptation for Few-Shot Continual Learning of Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal continual-learning budget step proving arriving task `T + 1` with `C` classes and `K` shots per class adds exact `C * K` new few-shot examples (`(T + 1) * (C * K) - T * (C * K) = C * K`):
2. Zero-axiom `[]` 10-task 5-way 4-shot VLM kernel.
-/

theorem route_refine_continual_step (T C K : Nat) :
    (T + 1) * (C * K) - T * (C * K) = C * K := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem route_refine_kernel : 10 * (5 * 4) = 200 := by
  rfl

#print axioms route_refine_continual_step
#print axioms route_refine_kernel
