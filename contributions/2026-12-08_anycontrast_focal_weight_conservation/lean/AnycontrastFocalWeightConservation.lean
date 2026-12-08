/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11604
  Cui et al. — AnyContrast: Representing Anything with Contrastive Supervision
  (20 theorems, Init-only).
-/

namespace AnycontrastFocalWeightConservation

def sumPair (u1 u2 : Nat) : Nat := u1 + u2

def focalNum (n ui : Nat) : Nat := n * ui

def weightedLoss (w1 w2 l1 l2 : Nat) : Nat := w1 * l1 + w2 * l2

theorem sumPair_comm (u1 u2 : Nat) : sumPair u1 u2 = sumPair u2 u1 :=
  Nat.add_comm u1 u2

theorem sumPair_ge_left (u1 u2 : Nat) : u1 <= sumPair u1 u2 :=
  Nat.le_add_right u1 u2

theorem sumPair_ge_right (u1 u2 : Nat) : u2 <= sumPair u1 u2 :=
  Nat.le_add_left u2 u1

theorem focal_pair_conservation (n u1 u2 : Nat) :
    focalNum n u1 + focalNum n u2 = n * sumPair u1 u2 := by
  unfold focalNum sumPair
  exact (Nat.mul_add n u1 u2).symm

theorem focal_uniform_pair (u : Nat) :
    focalNum 2 u = sumPair u u := by
  unfold focalNum sumPair
  exact Nat.two_mul u

theorem focalNum_le_n_sum (n u1 u2 : Nat) :
    focalNum n u1 <= n * sumPair u1 u2 :=
  Nat.mul_le_mul_left n (sumPair_ge_left u1 u2)

theorem focalNum_zero_u (n : Nat) : focalNum n 0 = 0 :=
  Nat.mul_zero n

theorem focalNum_zero_n (u : Nat) : focalNum 0 u = 0 :=
  Nat.zero_mul u

theorem focalNum_mono_u {n u1 u2 : Nat} (h : u1 <= u2) :
    focalNum n u1 <= focalNum n u2 :=
  Nat.mul_le_mul_left n h

theorem focalNum_mono_n {n1 n2 u : Nat} (h : n1 <= n2) :
    focalNum n1 u <= focalNum n2 u :=
  Nat.mul_le_mul_right u h

theorem focalNum_comm (n u : Nat) : focalNum n u = n * u := rfl

theorem weightedLoss_nonneg (w1 w2 l1 l2 : Nat) :
    0 <= weightedLoss w1 w2 l1 l2 :=
  Nat.zero_le _

theorem weightedLoss_zero_losses (w1 w2 : Nat) :
    weightedLoss w1 w2 0 0 = 0 := by
  unfold weightedLoss
  rw [Nat.mul_zero, Nat.mul_zero, Nat.add_zero]

theorem weightedLoss_zero_weights (l1 l2 : Nat) :
    weightedLoss 0 0 l1 l2 = 0 := by
  unfold weightedLoss
  rw [Nat.zero_mul, Nat.zero_mul, Nat.add_zero]

theorem weightedLoss_uniform_one (l1 l2 : Nat) :
    weightedLoss 1 1 l1 l2 = l1 + l2 := by
  unfold weightedLoss
  rw [Nat.one_mul, Nat.one_mul]

theorem weightedLoss_swap (w1 w2 l1 l2 : Nat) :
    weightedLoss w1 w2 l1 l2 = weightedLoss w2 w1 l2 l1 := by
  unfold weightedLoss
  exact Nat.add_comm (w1 * l1) (w2 * l2)

theorem weightedLoss_mono_l {w1 w2 l1a l1b l2a l2b : Nat}
    (h1 : l1a <= l1b) (h2 : l2a <= l2b) :
    weightedLoss w1 w2 l1a l2a <= weightedLoss w1 w2 l1b l2b :=
  Nat.add_le_add (Nat.mul_le_mul_left w1 h1) (Nat.mul_le_mul_left w2 h2)

theorem weightedLoss_bound_uniform_pair (u l1 l2 : Nat) :
    weightedLoss u u l1 l2 = u * (l1 + l2) := by
  unfold weightedLoss
  exact (Nat.mul_add u l1 l2).symm

theorem focalNum_sample : focalNum 4 3 = 12 := rfl

theorem weightedLoss_sample : weightedLoss 1 3 10 20 = 70 := rfl

end AnycontrastFocalWeightConservation
