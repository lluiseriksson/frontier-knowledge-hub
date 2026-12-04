/-!
# Parity-Replay Exact Self-Inverse Boolean-XOR Rollout Recovery (arXiv:2612.00739)
Original paper: Bo Li, Jiyu Wei, Zhanjie Zhang,
*Parity Replay: Recovering Unfiltered Rollouts from Filtered LLM Self-Training Logs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal XOR-parity recovery proving storing parity `xor a b` alongside retained rollout bit `a` exactly recovers filtered rollout bit `b` (`xor (xor a b) a = b`):
2. Zero-axiom `[]` `(true, false)` Parity-Replay kernel.
-/

theorem parity_replay_xor_recov (a b : Bool) :
    xor (xor a b) a = b := by
  cases a <;> cases b <;> rfl

theorem parity_replay_kernel : xor (xor true false) true = false ∧ xor (xor true true) true = true := by
  exact ⟨rfl, rfl⟩

#print axioms parity_replay_xor_recov
#print axioms parity_replay_kernel
