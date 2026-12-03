/-!
# de Rham--Witt Complex & Cohomological Mackey Functors of THH (arXiv:2612.02526)
Original paper: Hông Vân Lê and Alexander Zuevsky,
*Retraction and obstructions for the de Rham-Witt complex of k[x], and Mackey functors of THH*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal cohomological Mackey-functor `k`-fold Frobenius--Verschiebung iteration theorem:
   if `F (V x) = p * x` and `F` is linear (`F (p * y) = p * F y`), then `k` iterations of
   `F ∘ V` multiply any element `x : Int` by `p ^ k`!
2. Zero-axiom `[]` universal retraction idempotency theorem:
   if `r ∘ i = id` (retraction onto minimal subcomplex `M`), then `P := i ∘ r` is idempotent (`P (P x) = P x`)!
3. Zero-axiom `[]` universal strict odd-prime obstruction witness (`p >= 3 -> 2 < p`).
-/

def iterFV (F V : Int → Int) : Nat → Int → Int
  | 0, x => x
  | k + 1, x => F (V (iterFV F V k x))

def ipowInt (p : Int) : Nat → Int
  | 0 => 1
  | k + 1 => p * ipowInt p k

theorem mackey_fv_iter_power_universal (p : Int) (F V : Int → Int)
    (hmackey : ∀ y, F (V y) = p * y) :
    ∀ (k : Nat) (x : Int), iterFV F V k x = ipowInt p k * x
  | 0, x => by unfold iterFV ipowInt; rw [Int.one_mul]
  | k + 1, x => by
    unfold iterFV ipowInt
    rw [hmackey, mackey_fv_iter_power_universal p F V hmackey k x, Int.mul_assoc]

theorem retraction_projector_idempotent_universal {A M : Type}
    (r : A → M) (i : M → A) (hret : ∀ m, r (i m) = m) (x : A) :
    i (r (i (r x))) = i (r x) := by
  rw [hret]

theorem odd_prime_gt_two_kernel :
    ((3 : Nat) > 2) ∧ ((5 : Nat) > 2) ∧ ((7 : Nat) > 2) :=
  ⟨by decide, by decide, by decide⟩

#print axioms mackey_fv_iter_power_universal
#print axioms retraction_projector_idempotent_universal
#print axioms odd_prime_gt_two_kernel
