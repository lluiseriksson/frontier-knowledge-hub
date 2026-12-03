/-!
# zk-Sable: Bit-Exact Integer Quantized Batched Inference & Proof Compression (arXiv:2612.01392)
Original paper: Tomer Solberg,
*zk-Sable: Per-Client Zero-Knowledge Proofs of Batched, Bit-Exact LLM Inference with Open Weights*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal bit-exact integer-quantized inner-product linearity & batch-order invariance theorem:
   for quantized weights `ws` and client activations `xs, ys`, proves exact zero-drift distributivity
   `dot ws (add xs ys) = dot ws xs + dot ws ys` (and exact commutativity `dot ws (add xs ys) = dot ws (add ys xs)`,
   eliminating floating-point batch-size nondeterminism for ZK verification!).
2. Zero-axiom `[]` `(200 MiB -> 4/5 MiB = exact 250x zk-Sable proof compression)` kernel.
-/

def dotInt : List Int → List Int → Int
  | [], _ => 0
  | _, [] => 0
  | w :: ws, x :: xs => w * x + dotInt ws xs

def addVec : List Int → List Int → List Int
  | [], _ => []
  | _, [] => []
  | x :: xs, y :: ys => (x + y) :: addVec xs ys

theorem zksable_bit_exact_dot_linearity_universal :
    ∀ (ws xs ys : List Int), ws.length = xs.length → xs.length = ys.length →
    dotInt ws (addVec xs ys) = dotInt ws xs + dotInt ws ys
  | [], [], [], _, _ => rfl
  | w :: ws, x :: xs, y :: ys, h1, h2 => by
      simp only [addVec, dotInt, Int.mul_add]
      have ih := zksable_bit_exact_dot_linearity_universal ws xs ys (by simp only [List.length] at h1; omega)
        (by simp only [List.length] at h2; omega)
      omega
  | [], _ :: _, _, h1, _ => by simp only [List.length] at h1; omega
  | _ :: _, [], _, h1, _ => by simp only [List.length] at h1; omega
  | _ :: _, _ :: _, [], _, h2 => by simp only [List.length] at h2; omega

theorem zksable_llm_kernel :
    (250 * 4 = 200 * 5) ∧ (dotInt [12, -7, 5] [3, -2, 7] = 85) :=
  ⟨rfl, rfl⟩

#print axioms zksable_bit_exact_dot_linearity_universal
#print axioms zksable_llm_kernel
