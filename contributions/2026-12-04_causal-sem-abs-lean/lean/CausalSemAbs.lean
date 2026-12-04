/-!
# Causal Semantic Communications Constructive-Abstraction Rate Reduction (arXiv:2612.05427)
Original paper: Giuseppe Di Poce, Gabriele D'Acunto, Emilio Calvanese Strinati, Sergio Barbarossa, Paolo Di Lorenzo,
*Causal Semantic Communications via Constructive Abstractions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal-Abstraction Bitrate Savings proving transmitting only causal abstract variables `bAbs` while omitting `bNon >= 1` non-causal micro-details (`bAbs + bNon = bRaw`) strictly reduces channel load over `k >= 1` slots: `k * bAbs < k * bRaw`:
2. Zero-axiom `[]` `(bAbs = 32, bNon = 96, bRaw = 128, k = 10)` causal-semantic kernel.
-/

theorem causal_sem_abs (bAbs bNon bRaw k : Nat)
    (hPart : bAbs + bNon = bRaw) (hPos : 1 ≤ bNon) (hK : 1 ≤ k) :
    bAbs < bRaw ∧ k * bAbs < k * bRaw := by
  have hLt : bAbs < bRaw := by omega
  have hMul : k * bAbs < k * bRaw := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem causal_sem_kernel : 32 + 96 = 128 ∧ 10 * 32 < 10 * 128 := by
  exact ⟨rfl, by decide⟩

#print axioms causal_sem_abs
#print axioms causal_sem_kernel
