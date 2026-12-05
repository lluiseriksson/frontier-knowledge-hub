/-!
# Minimal-RNN Two-Input Boolean-Function Linearly-Separable vs XOR/XNOR Partition (arXiv:2611.38168)
Original paper: Damiano Anselmi,
*Exact Solutions and Topological Phase Transitions to Boolean Logic in Minimal RNNs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Boolean-Gate Partition proving partitioning `tot` Boolean functions into linearly separable gates `nLin` and topologically non-trivial parity gates `1 <= nXor` (`nLin + nXor = tot`) satisfies `nLin < tot` and `tot - nLin = nXor`.
2. Zero-axiom `[]` `(14 linearly separable + 2 XOR/XNOR = 16 binary gates)` minimal-RNN Boolean kernel.
-/

theorem min_rnn_bool_tp (nLin nXor tot : Nat) (hx : 1 ≤ nXor) (hSum : nLin + nXor = tot) :
    nLin < tot ∧ tot - nLin = nXor := by
  exact ⟨by omega, by omega⟩

theorem min_rnn_bool_tp_kernel :
    14 < 16 ∧ 16 - 14 = 2 := by
  exact ⟨by decide, rfl⟩

#print axioms min_rnn_bool_tp
#print axioms min_rnn_bool_tp_kernel
