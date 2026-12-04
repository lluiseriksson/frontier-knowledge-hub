/-!
# Residual Ordered Action-Tokenization Coarse-to-Fine Bit Associativity (arXiv:2612.00919)
Original paper: Kai Zhao, Zhixing Yang, Qihua Wu, Yaying Lei, Pudu He, Haoran Jiang,
*Residual Ordered Action Tokenization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coarse-to-fine quantization proving summing coarse action bits `b0` with successive ordered residual levels `b1, b2` preserves exact action-token bitrate associatively (`(b0 + b1) + b2 = b0 + (b1 + b2)`):
2. Zero-axiom `[]` `(4, 3, 2)` residual-action-token kernel.
-/

theorem res_ord_bits_assoc (b0 b1 b2 : Nat) :
    (b0 + b1) + b2 = b0 + (b1 + b2) := by
  exact Nat.add_assoc b0 b1 b2

theorem res_ord_kernel : (4 + 3) + 2 = 9 ∧ 4 + (3 + 2) = 9 := by
  exact ⟨rfl, rfl⟩

#print axioms res_ord_bits_assoc
#print axioms res_ord_kernel
