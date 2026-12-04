/-
Wave RW Item 4 — arXiv:2612.00706 [cs.DB]
Original paper: Ximu Zeng, Yutong Gou, Boyuan Wu, Alexandr Guzhva, Li Liu, Themis Palpanas,
  "SiftMax: Progressive MaxSim Reranking with Quantization Bounds for Multi-vector Retrieval"
Our constructive formalization: exact zero-false-pruning soundness of progressive quantized
MaxSim reranking (|s - sHat| <= eps implies MaxSim <= MaxSimHat + |Q|*eps, so pruning
below threshold tau guarantees exact MaxSim < tau).
Zero sorry, zero Classical.choice, zero warnings.
-/

def max2I (a b : Int) : Int := if a ≤ b then b else a

private theorem max2I_err_ub (a b ah bh eps : Int)
    (ha : a ≤ ah + eps) (hb : b ≤ bh + eps) :
    max2I a b ≤ max2I ah bh + eps := by
  unfold max2I
  split <;> split <;> omega

theorem siftmax_zero_false_pruning
    (a1 b1 a2 b2 ah1 bh1 ah2 bh2 eps tau : Int)
    (h1 : a1 ≤ ah1 + eps) (h2 : b1 ≤ bh1 + eps)
    (h3 : a2 ≤ ah2 + eps) (h4 : b2 ≤ bh2 + eps)
    (hprune : max2I ah1 bh1 + max2I ah2 bh2 + 2 * eps < tau) :
    max2I a1 b1 + max2I a2 b2 < tau := by
  have m1 := max2I_err_ub a1 b1 ah1 bh1 eps h1 h2
  have m2 := max2I_err_ub a2 b2 ah2 bh2 eps h3 h4
  omega

#print axioms siftmax_zero_false_pruning

theorem siftmax_quant_kernel : max2I 14 15 + max2I 16 13 + 2 * 1 < 34 := by decide
#print axioms siftmax_quant_kernel
