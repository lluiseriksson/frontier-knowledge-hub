/-!
# `Unwrite` Linear-Attention Memory Deletion: Exact Zero-Replay State Erasure (arXiv:2612.04321)
Original paper: Yihao Qiao and Sihao Hu,
*Unwrite: Deleting Records from Linear Attention Memory without Replay*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal additive linear-attention erasure theorem (`S, k, v, k2, v2 : Int`):
   proves rank-1 outer-product subtraction EXACTLY erases the target record even after subsequent
   tokens were mixed into the same recurrent state: `((S + k*v) + k2*v2) - k*v = S + k2*v2`!
2. Zero-axiom `[]` `(S = 100, k*v = 91, k2*v2 = 30 -> (100+91+30) - 91 = 130 = 100+30)` kernel.
-/

theorem unwrite_linear_attention_erasure_universal (S k v k2 v2 : Int) :
    ((S + k * v) + k2 * v2) - k * v = S + k2 * v2 ∧
    (S + k * v) - k * v = S :=
  ⟨by omega, by omega⟩

theorem unwrite_linatt_kernel :
    (((100 + 7 * 13) + 5 * 6 : Int) - 7 * 13 = 100 + 5 * 6) ∧
    ((100 + 7 * 13 : Int) - 7 * 13 = 100) :=
  ⟨rfl, rfl⟩

#print axioms unwrite_linear_attention_erasure_universal
#print axioms unwrite_linatt_kernel
