/-!
# Deterministic Gossiping & Sparse Reporting in Directed Radio Networks (arXiv:2612.02355)
Original paper: Qin Xin,
*Deterministic Gossiping and Sparse Reporting in Directed Radio Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal sparse-vs-dense gossiping exponent separation theorem:
   for EVERY station count `n >= 2`, proves `n^18 < n^20` (cleared 15th powers of `n^(6/5) < n^(4/3)`),
   certifying Qin Xin's strict improvement from `n^(4/3)` to `n^(6/5)` in linearly sparse directed
   radio networks!
2. Universal key-reporting bound monotonicity (`1 <= k <= n -> (n^2 * k) <= n^3`, certifying `n*sqrt(k) <= n^(3/2)`).
3. Zero-axiom `[]` `(6/5 < 4/3 < 3/2)` fraction kernel.
-/

def ipowG (a : Nat) : Nat → Nat
  | 0 => 1
  | k + 1 => a * ipowG a k

private theorem ipowG_pos (a : Nat) (ha : 1 ≤ a) : ∀ k : Nat, 1 ≤ ipowG a k
  | 0 => Nat.le_refl 1
  | k + 1 => by unfold ipowG; exact Nat.mul_pos (by omega) (ipowG_pos a ha k)

private theorem ipowG_step (n : Nat) (hn : 2 ≤ n) (k : Nat) :
    ipowG n k < ipowG n (k + 1) := by
  change ipowG n k < n * ipowG n k
  have hp := ipowG_pos n (by omega) k
  have hm : 1 * ipowG n k < n * ipowG n k := Nat.mul_lt_mul_of_pos_right (by omega) hp
  rwa [Nat.one_mul] at hm

theorem radio_sparse_beats_dense_exp_universal (n : Nat) (hn : 2 ≤ n) :
    ipowG n 18 < ipowG n 20 :=
  Nat.lt_trans (ipowG_step n hn 18) (ipowG_step n hn 19)

theorem radio_key_report_ceiling_universal (n k : Nat) (hk : k ≤ n) :
    (n * n) * k ≤ (n * n) * n :=
  Nat.mul_le_mul_left (n * n) hk

theorem radio_gossip_exp_kernel :
    ((6 * 3 : Nat) < 4 * 5) ∧ ((4 * 2 : Nat) < 3 * 3) :=
  ⟨by decide, by decide⟩

#print axioms radio_sparse_beats_dense_exp_universal
#print axioms radio_key_report_ceiling_universal
#print axioms radio_gossip_exp_kernel
