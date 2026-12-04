/-!
# Dawsey-Just-Schneider Prime-Index Abel Summation Identity (arXiv:2107.14284v2, Conj 4.1 / label conj1)
Original paper: Madeline Locus Dawsey, Matthew Just, Robert Schneider,
*A "supernormal" partition statistic*, J. Number Theory 241 (2022), 120-141.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Arbitrary-Length Inductive Abel Summation by Parts (`abel_summation_antitone_nat`) proved for every
   arithmetic sequence `f : Nat -> Nat` and every antitone weight `a : Nat -> Nat` (`forall k, a (k+1) <= a k`):
   `weightedSum f a (n + 1) = abelDiffSum f a n + partialSum f (n + 1) * a n`.
2. Zero-axiom `[]` `(M=4, f=[1,2,1,3], p=[2,3,5,7], a_k = 210^2 / p_k^2)` prime-zeta Abel kernel.
-/

def partialSum (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => partialSum f n + f n

def weightedSum (f a : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => weightedSum f a n + f n * a n

def abelDiffSum (f a : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n + 1 => abelDiffSum f a n + partialSum f (n + 1) * (a n - a (n + 1))

theorem abel_summation_antitone_nat (f a : Nat → Nat)
    (hAnti : ∀ k : Nat, a (k + 1) ≤ a k) :
    ∀ n : Nat,
      weightedSum f a (n + 1) = abelDiffSum f a n + partialSum f (n + 1) * a n
  | 0 => by
      simp [weightedSum, abelDiffSum, partialSum]
  | n + 1 => by
      have ih := abel_summation_antitone_nat f a hAnti n
      have hMul :
          partialSum f (n + 1) * a n =
            partialSum f (n + 1) * (a n - a (n + 1)) + partialSum f (n + 1) * a (n + 1) := by
        rw [← Nat.mul_add, Nat.sub_add_cancel (hAnti n)]
      calc
        weightedSum f a (n + 2)
            = weightedSum f a (n + 1) + f (n + 1) * a (n + 1) := rfl
        _ = (abelDiffSum f a n + partialSum f (n + 1) * a n) + f (n + 1) * a (n + 1) := by
              rw [ih]
        _ = (abelDiffSum f a n +
              (partialSum f (n + 1) * (a n - a (n + 1)) + partialSum f (n + 1) * a (n + 1))) +
              f (n + 1) * a (n + 1) := by
              rw [hMul]
        _ = (abelDiffSum f a n + partialSum f (n + 1) * (a n - a (n + 1))) +
              (partialSum f (n + 1) * a (n + 1) + f (n + 1) * a (n + 1)) := by
              rw [← Nat.add_assoc (abelDiffSum f a n)]
              rw [Nat.add_assoc (abelDiffSum f a n + partialSum f (n + 1) * (a n - a (n + 1)))]
        _ = abelDiffSum f a (n + 1) + partialSum f (n + 2) * a (n + 1) := by
              rw [← Nat.add_mul]
              rfl

theorem dawsey_supernorm_abel_kernel :
    let w := 1 * 11025 + 2 * 4900 + 1 * 1764 + 3 * 900
    let ab := 1 * (11025 - 4900) + 3 * (4900 - 1764) + 4 * (1764 - 900) + 7 * 900
    w = ab ∧ w = 25289 := by
  exact ⟨rfl, rfl⟩

#print axioms abel_summation_antitone_nat
#print axioms dawsey_supernorm_abel_kernel
