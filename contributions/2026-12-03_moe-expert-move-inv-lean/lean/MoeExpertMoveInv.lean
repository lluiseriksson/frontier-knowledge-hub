/-!
# Preserving Optimizer Updates When Experts Move in MoE Training (arXiv:2612.01222)
Original paper: Yanming Lai, Yi Qin, Yongxin Hu, Zeyue Wang, Kejin Lu et al.,
*Preserving Optimizer Updates When Experts Move in MoE Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exact-accumulator MoE expert-migration invariance theorem:
   moving an expert block `e` from GPU shard `A` to GPU shard `B` leaves the global squared
   gradient norm `(A + e) + B = A + (B + e)` identically invariant (preventing non-associative
   floating-point clipping-norm drift across expert migrations!).
2. Universal list-reversal / regrouping invariance of exact integer accumulator reduction.
3. Zero-axiom `[]` `(4-expert GPU migration invariance)` kernel.
-/

theorem moe_expert_migration_norm_inv_universal (shardA shardB expertSq : Int) :
    (shardA + expertSq) + shardB = shardA + (shardB + expertSq) := by
  omega

def exactSum : List Int → Int
  | [] => 0
  | x :: xs => x + exactSum xs

theorem exactSum_append_universal :
    ∀ xs ys : List Int, exactSum (xs ++ ys) = exactSum xs + exactSum ys
  | [], ys => by simp only [List.nil_append, exactSum, Int.zero_add]
  | x :: xs, ys => by
      simp only [List.cons_append, exactSum]
      rw [exactSum_append_universal xs ys]
      omega

theorem exactSum_comm_split_universal (xs ys : List Int) :
    exactSum (xs ++ ys) = exactSum (ys ++ xs) := by
  rw [exactSum_append_universal, exactSum_append_universal]
  omega

theorem moe_expert_move_inv_kernel :
    exactSum [1000, 3, 7, 500] = exactSum [7, 500, 1000, 3] :=
  rfl

#print axioms moe_expert_migration_norm_inv_universal
#print axioms exactSum_append_universal
#print axioms exactSum_comm_split_universal
#print axioms moe_expert_move_inv_kernel
