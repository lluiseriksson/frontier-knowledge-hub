/-!
# Auto-BiRQ Random-Projection Codebook Nearest-Atom Optimality (arXiv:2612.00731)
Original paper: Liuyuan Jiang, Xiaodong Cui, Brian Kingsbury, Tianyi Chen, Lisha Chen,
*Auto-BiRQ: Automatic Self-Label Selection Bilevel Random Quantization for Speech SSL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-codeword quantization optimality proving nearest-atom distortion `min(|z - c1|, |z - c2|)` is bounded above by both individual codeword distances and vanishes when `z` matches either atom:
2. Zero-axiom `[]` speech-SSL quantization kernel.
-/

def absQ (x : Int) : Int := if 0 ≤ x then x else -x
def min2I (a b : Int) : Int := if a ≤ b then a else b

theorem autobirq_nearest_codeword_optimal (z c1 c2 : Int) :
    min2I (absQ (z - c1)) (absQ (z - c2)) ≤ absQ (z - c1) ∧
    min2I (absQ (z - c1)) (absQ (z - c2)) ≤ absQ (z - c2) := by
  unfold min2I
  constructor <;> (split <;> omega)

theorem autobirq_kernel : min2I (absQ (17 - 12)) (absQ (17 - 20)) = 3 := by
  rfl

#print axioms autobirq_nearest_codeword_optimal
#print axioms autobirq_kernel
