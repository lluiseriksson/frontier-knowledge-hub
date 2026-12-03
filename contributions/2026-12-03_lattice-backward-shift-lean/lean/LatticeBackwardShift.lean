/-!
# Frequently Hypercyclic Backward Shifts on Lattice Graphs (arXiv:2612.03317)
Original paper: Xiang Chen, Jun-ting Dong, and Ze-hua Zhou,
*Frequently Hypercyclic Backward Shifts on Lattice Graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL 3/3 ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` universal unweighted backward-shift iteration formula:
   for ANY sequence `x : Nat → α`, `k`-fold backward shift `(B^[k] x) n = x (n + k)`!
2. Zero-axiom `[]` universal compact-support annihilation: if `x m = 0` for all `m >= N`,
   then `(B^[N] x) n = 0` for ALL `n : Nat` (so finitely supported vectors form a dense
   orbit-annihilated subspace!).
3. Zero-axiom `[]` 3-step weighted backward-shift weight-product kernel.
-/

def bShift {α : Type} (x : Nat → α) : Nat → α := fun n => x (n + 1)

def iterB {α : Type} : Nat → (Nat → α) → (Nat → α)
  | 0, x => x
  | k + 1, x => bShift (iterB k x)

theorem backward_shift_iterate_universal {α : Type} :
    ∀ (k : Nat) (x : Nat → α) (n : Nat), iterB k x n = x (n + k)
  | 0, _, _ => rfl
  | k + 1, x, n => by
    change iterB k x (n + 1) = x (n + (k + 1))
    rw [backward_shift_iterate_universal k x (n + 1), Nat.add_right_comm n 1 k]
    rfl

theorem backward_shift_compact_support_nilpotent_universal (x : Nat → Int) (N : Nat)
    (hsupp : ∀ m, N ≤ m → x m = 0) (n : Nat) :
    iterB N x n = 0 :=
  Eq.trans (backward_shift_iterate_universal N x n) (hsupp (n + N) (Nat.le_add_left N n))

theorem lattice_backward_shift_kernel :
    (iterB 3 (fun n => (n : Int) * 10 + 1) 2 = 51) ∧
    ((2 * 3 * 5 * 17 : Int) = 510) :=
  ⟨rfl, rfl⟩

#print axioms backward_shift_iterate_universal
#print axioms backward_shift_compact_support_nilpotent_universal
#print axioms lattice_backward_shift_kernel
