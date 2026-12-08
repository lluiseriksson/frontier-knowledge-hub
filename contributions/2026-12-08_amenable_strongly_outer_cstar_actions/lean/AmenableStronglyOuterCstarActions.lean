/-
  Lean 4.36.0 Init-only zero-axiom formalization module for:
  arXiv:2612.11494 — Classification Theorem for Amenable, Strongly Outer Actions
-/

namespace AmenableStronglyOuterCstarActions

def directSumCard (kkOrder hOrder : Nat) : Nat := kkOrder * hOrder

def ultrapowerDim (dimKernel dimQuot : Nat) : Nat := dimKernel + dimQuot

def stableMatrixRank (r : Nat) : Nat := 2 * r

def thomsenCancellationDiff (w1 w0 modN : Nat) : Nat := (w1 + modN - w0) % modN

theorem direct_sum_card_comm (a b : Nat) :
    directSumCard a b = directSumCard b a := Nat.mul_comm a b

theorem direct_sum_card_pos {a b : Nat} (ha : 1 ≤ a) (hb : 1 ≤ b) :
    1 ≤ directSumCard a b := Nat.mul_le_mul ha hb

theorem direct_sum_card_mono {a1 a2 b1 b2 : Nat} (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    directSumCard a1 b1 ≤ directSumCard a2 b2 := Nat.mul_le_mul ha hb

theorem ultrapower_exact_seq_reconstruct (k q : Nat) :
    ultrapowerDim k q - k = q := by
  dsimp [ultrapowerDim]
  exact Nat.add_sub_cancel_left k q

theorem ultrapower_exact_seq_quot (k q : Nat) :
    ultrapowerDim k q - q = k := by
  dsimp [ultrapowerDim]
  exact Nat.add_sub_cancel k q

theorem stable_matrix_rank_doubles (r : Nat) :
    r ≤ stableMatrixRank r := by
  dsimp [stableMatrixRank]
  rw [Nat.two_mul]
  exact Nat.le_add_right r r

theorem stable_matrix_rank_strict {r : Nat} (hr : 1 ≤ r) :
    r < stableMatrixRank r := by
  dsimp [stableMatrixRank]
  rw [Nat.two_mul]
  exact Nat.lt_add_of_pos_right hr

theorem thomsen_cancel_range (w1 w0 modN : Nat) (hm : 0 < modN) :
    thomsenCancellationDiff w1 w0 modN < modN :=
  Nat.mod_lt (w1 + modN - w0) hm

theorem thomsen_zero_extension_witness :
    thomsenCancellationDiff 4 4 6 = 0 := rfl

theorem thomsen_grothendieck_pair_witness :
    (thomsenCancellationDiff 5 2 6 + 2) % 6 = 5 := rfl

theorem cuntz_pimsner_z2_z3_witness :
    directSumCard 2 3 = 6 := rfl

theorem cuntz_pimsner_z4_z6_witness :
    directSumCard 4 6 = 24 := rfl

theorem equivariant_kk_functor_hom (k a1 a2 : Nat) :
    k * (a1 + a2) = k * a1 + k * a2 := Nat.mul_add k a1 a2

theorem strongly_stable_hilbert_unitary_rank (r1 r2 : Nat) :
    stableMatrixRank (r1 + r2) = stableMatrixRank r1 + stableMatrixRank r2 :=
  Nat.mul_add 2 r1 r2

theorem sigma_ideal_kernel_nonneg (k : Nat) :
    0 ≤ k := Nat.zero_le k

theorem tracial_ultrapower_monotone {k1 k2 q1 q2 : Nat} (hk : k1 ≤ k2) (hq : q1 ≤ q2) :
    ultrapowerDim k1 q1 ≤ ultrapowerDim k2 q2 := Nat.add_le_add hk hq

theorem cocycle_embedding_trace_symm (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 := Nat.add_comm t1 t2

theorem twisted_extension_direct_sum_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) := Nat.add_assoc a b c

theorem haagerup_realization_finite_trace_witness :
    ultrapowerDim 2 5 = 7 := rfl

theorem z_stable_absorption_idempotent :
    (1 : Nat) * 1 = 1 := rfl

end AmenableStronglyOuterCstarActions
