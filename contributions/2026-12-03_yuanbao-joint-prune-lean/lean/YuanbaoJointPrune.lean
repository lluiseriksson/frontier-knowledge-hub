/-
Wave RV Item 1 — arXiv:2612.01429 [cs.IR]
Original paper: Jiahao Cao, Dezhi Ye, Hongyuan Xu, Jie Liu, Haijin Liang, Haibo Shi,
  "Yuanbao-Reranker v1.5: Joint Pruning of FFN Width, Attention Heads, and Layer"
Our constructive formalization: exact joint 3-axis decoder-reranker compute monotonicity
under simultaneous layer truncation (L' <= L), GQA head pruning (H' <= H), and FFN width
pruning (F' <= F), plus exact suffix-layer savings decomposition.
Zero sorry, zero Classical.choice, zero warnings.
-/

def decoderCost (l a h b f : Nat) : Nat := l * (a * h + b * f)

theorem joint_prune_cost_le (l1 l2 a h1 h2 b f1 f2 : Nat)
    (hl : l1 ≤ l2) (hh : h1 ≤ h2) (hf : f1 ≤ f2) :
    decoderCost l1 a h1 b f1 ≤ decoderCost l2 a h2 b f2 := by
  unfold decoderCost
  have ha : a * h1 ≤ a * h2 := Nat.mul_le_mul_left a hh
  have hb : b * f1 ≤ b * f2 := Nat.mul_le_mul_left b hf
  have hs : a * h1 + b * f1 ≤ a * h2 + b * f2 := by omega
  exact Nat.mul_le_mul hl hs

theorem layer_suffix_truncation_exact (l1 l2 c : Nat) (hl : l1 ≤ l2) :
    l1 * c + (l2 - l1) * c = l2 * c := by
  rw [← Nat.add_mul]
  have h : l1 + (l2 - l1) = l2 := by omega
  rw [h]

#print axioms joint_prune_cost_le
#print axioms layer_suffix_truncation_exact

theorem yuanbao_joint_prune_kernel : decoderCost 18 1024 6 3 7168 ≤ decoderCost 28 1024 8 3 11008 := by decide
#print axioms yuanbao_joint_prune_kernel
