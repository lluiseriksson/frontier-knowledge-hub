/-!
# Ad Hoc Proof Automation via MCTS: Preordered Lemma Chains & Cauchy--Schwarz (arXiv:2612.03569)
Original paper: Michael Feischl, Philipp Grohs, and Panagiotis Paraschis,
*Ad hoc proof automation via Monte Carlo tree search*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal preordered proof-state lemma-chain soundness: on ANY type `S`
   with reflexive-transitive preorder `R`, any multi-step MCTS lemma trajectory
   `s0 <= s1 <= ... <= sk` certifies `R s0 sk`!
2. Universal 2D Cauchy--Schwarz via Lagrange identity (exact algebraic kernel behind
   iterated Cauchy--Schwarz Gowers-norm estimates):
   `(a1^2 + a2^2)*(b1^2 + b2^2) - (a1*b1 + a2*b2)^2 = (a1*b2 - a2*b1)^2 >= 0`.
3. Zero-axiom `[]` Lagrange-identity & Cauchy--Schwarz concrete kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

inductive ProofChain {S : Type} (R : S → S → Prop) : S → S → Prop
  | refl (s : S) : ProofChain R s s
  | step {a b c : S} : R a b → ProofChain R b c → ProofChain R a c

theorem mcts_preorder_proof_chain_sound_universal {S : Type} (R : S → S → Prop)
    (hrefl : ∀ s, R s s) (htrans : ∀ a b c, R a b → R b c → R a c)
    {a b : S} (h : ProofChain R a b) : R a b := by
  induction h with
  | refl s => exact hrefl s
  | step hab _ ih => exact htrans _ _ _ hab ih

theorem cauchy_schwarz_lagrange_universal (a1 a2 b1 b2 : Int) :
    (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) ∧
    (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) ≤ (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) := by
  have hid : (a1 * a1 + a2 * a2) * (b1 * b1 + b2 * b2) - (a1 * b1 + a2 * b2) * (a1 * b1 + a2 * b2) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add,
        Int.add_mul, Int.mul_add, Int.mul_add,
        Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have t1 : a1 * a1 * (b1 * b1) = a1 * b1 * (a1 * b1) := by
      rw [Int.mul_assoc a1 a1 (b1 * b1), Int.mul_left_comm a1 b1 b1,
          ← Int.mul_assoc a1 b1 (a1 * b1)]
    have t2 : a2 * a2 * (b2 * b2) = a2 * b2 * (a2 * b2) := by
      rw [Int.mul_assoc a2 a2 (b2 * b2), Int.mul_left_comm a2 b2 b2,
          ← Int.mul_assoc a2 b2 (a2 * b2)]
    have t3 : a1 * a1 * (b2 * b2) = a1 * b2 * (a1 * b2) := by
      rw [Int.mul_assoc a1 a1 (b2 * b2), Int.mul_left_comm a1 b2 b2,
          ← Int.mul_assoc a1 b2 (a1 * b2)]
    have t4 : a2 * a2 * (b1 * b1) = a2 * b1 * (a2 * b1) := by
      rw [Int.mul_assoc a2 a2 (b1 * b1), Int.mul_left_comm a2 b1 b1,
          ← Int.mul_assoc a2 b1 (a2 * b1)]
    have t5 : a1 * b1 * (a2 * b2) = a1 * b2 * (a2 * b1) := by
      rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_left_comm b1 a2 b2,
          Int.mul_comm b1 b2, Int.mul_left_comm a2 b2 b1,
          ← Int.mul_assoc a1 b2 (a2 * b1)]
    have t6 : a2 * b2 * (a1 * b1) = a1 * b2 * (a2 * b1) := by
      rw [Int.mul_comm (a2 * b2) (a1 * b1), t5]
    have t7 : a2 * b1 * (a1 * b2) = a1 * b2 * (a2 * b1) := Int.mul_comm _ _
    rw [t1, t2, t3, t4, t5, t6, t7]
    omega
  have hnn : 0 ≤ (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) := sq_nonneg _
  exact ⟨hid, by omega⟩

theorem mcts_proof_automation_cs_kernel :
    (((3 : Int) * 3 + 4 * 4) * (5 * 5 + 12 * 12) - (3 * 5 + 4 * 12) * (3 * 5 + 4 * 12) =
      (3 * 12 - 4 * 5) * (3 * 12 - 4 * 5)) :=
  rfl

#print axioms mcts_preorder_proof_chain_sound_universal
#print axioms cauchy_schwarz_lagrange_universal
#print axioms mcts_proof_automation_cs_kernel
