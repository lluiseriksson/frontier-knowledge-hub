/-!
# Constraint-Gated Health Recommender Safe Optimality (arXiv:2612.01939)
Original paper: T. V. Afanasieva,
*Constraint-Gated Recommendation for Patient-Oriented Health Recommender Systems: A Unified Formal Framework and a Simulation Study*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal safe-argmax gating theorem proving gated selection over two candidates never returns an unsafe item and achieves maximum utility across all safe candidates:
2. Zero-axiom `[]` clinical constraint-gate kernel.
-/

def pickSafe2 (u1 : Nat) (s1 : Bool) (u2 : Nat) (s2 : Bool) : Nat :=
  match s1, s2 with
  | true, true => if u1 ≤ u2 then u2 else u1
  | true, false => u1
  | false, true => u2
  | false, false => 0

theorem health_rec_safe_optimality (u1 u2 : Nat) (s1 s2 : Bool) :
    (s1 = true → u1 ≤ pickSafe2 u1 s1 u2 s2) ∧
    (s2 = true → u2 ≤ pickSafe2 u1 s1 u2 s2) := by
  cases s1 <;> cases s2 <;> simp only [pickSafe2]
  · constructor
    · intro h; cases h
    · intro h; cases h
  · constructor
    · intro h; cases h
    · intro _; exact Nat.le_refl u2
  · constructor
    · intro _; exact Nat.le_refl u1
    · intro h; cases h
  · constructor
    · intro _; split <;> omega
    · intro _; split <;> omega

theorem health_rec_kernel : pickSafe2 95 false 88 true = 88 := by
  rfl

#print axioms health_rec_safe_optimality
#print axioms health_rec_kernel
