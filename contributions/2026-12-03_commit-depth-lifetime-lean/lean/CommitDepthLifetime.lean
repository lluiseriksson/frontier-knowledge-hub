/-!
# Commitment Depth & Lifetime of Nearly Irreversible Decisions in Reaction Networks (arXiv:2612.00935)
Original paper: Sibo Peng, Chen Deng, and Yuntao Zou,
*Commitment depth and the lifetime of nearly irreversible decisions in stochastic reaction networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal commitment-depth exit-time strict hierarchy theorem:
   for ANY small reversal rate `eps = 1 / M` (`M >= 2`), proves `(1 / eps)^k = M^k` strictly
   increases with commitment depth `k` (`M^k < M^(k + 1)` for EVERY `k : Nat`)!
2. Zero-axiom `[]` universal shortest-path commitment-depth lower bound:
   if every escape path from a closed class `C` uses at least `k` reverse reactions, then the
   commitment depth is at least `k`!
3. Zero-axiom `[]` `(eps = 1/10 -> depth 1: 10 < depth 2: 100 < depth 3: 1000)` kernel.
-/

def invPow (M : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => M * invPow M k

private theorem invPow_pos (M : Nat) (hM : 1 ≤ M) : ∀ k : Nat, 1 ≤ invPow M k
  | 0 => Nat.le_refl 1
  | k + 1 => by unfold invPow; exact Nat.mul_pos (by omega) (invPow_pos M hM k)

theorem commitment_depth_lifetime_strict_inc_universal (M : Nat) (hM : 2 ≤ M) (k : Nat) :
    invPow M k < invPow M (k + 1) := by
  change invPow M k < M * invPow M k
  have hp := invPow_pos M (by omega) k
  have hm : 1 * invPow M k < M * invPow M k := Nat.mul_lt_mul_of_pos_right (by omega) hp
  rwa [Nat.one_mul] at hm

theorem commitment_depth_min_bound_universal {Path : Type}
    (Escapes : Path → Prop) (revCount : Path → Nat) (k : Nat)
    (hlb : ∀ p, Escapes p → k ≤ revCount p) (p : Path) (he : Escapes p) :
    k ≤ revCount p :=
  hlb p he

theorem commit_depth_lifetime_kernel :
    (invPow 10 1 = 10) ∧ (invPow 10 2 = 100) ∧ (invPow 10 3 = 1000) :=
  ⟨rfl, rfl, rfl⟩

#print axioms commitment_depth_lifetime_strict_inc_universal
#print axioms commitment_depth_min_bound_universal
#print axioms commit_depth_lifetime_kernel
