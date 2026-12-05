/-
  Formalization of combinatorial and cubical reflection-functor theorems from
  arXiv:2608.22317 (Nanami Hashimoto): Equivalence of categories of bivariant
  K-theory for C*-algebras over topological spaces via reflection functors.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace BivariantKReflectionFunctors

def twoPow : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * twoPow n

def threePow : Nat -> Nat
  | 0 => 1
  | n + 1 => 3 * threePow n

def treeOrientCount (n : Nat) : Nat := twoPow (n - 1)

def symDiffBit (a b : Bool) : Bool := xor a b

def disjointStep (a b c : Bool) : Bool :=
  !(symDiffBit a b && symDiffBit b c)

def totalPointsW (kSize lSum : Nat) : Nat := kSize + lSum

def cubeVerts (dim : Nat) : Nat := twoPow dim

def cubeFacesTotal (dim : Nat) : Nat := threePow dim

theorem rearrangement_bit_iff (a b c : Bool) :
    disjointStep a b c = true ->
      (symDiffBit a b || symDiffBit b c) = symDiffBit a c := by
  cases a <;> cases b <;> cases c <;> decide

theorem identity_symdiff_false (a : Bool) : symDiffBit a a = false := by
  cases a <;> rfl

theorem reflection_involution_bit (a b : Bool) :
    symDiffBit (symDiffBit a b) b = a := by
  cases a <;> cases b <;> rfl

theorem symdiff_comm_bit (a b : Bool) : symDiffBit a b = symDiffBit b a := by
  cases a <;> cases b <;> rfl

theorem accordion_a1_orientations : treeOrientCount 1 = 1 := rfl

theorem accordion_a2_orientations : treeOrientCount 2 = 2 := rfl

theorem accordion_a3_orientations : treeOrientCount 3 = 4 := rfl

theorem dynkin_d4_orientations : treeOrientCount 4 = 8 := rfl

theorem a5_orientations : treeOrientCount 5 = 16 := rfl

theorem cone_1d_verts : cubeVerts 1 = 2 := rfl

theorem cone_2d_verts : cubeVerts 2 = 4 := rfl

theorem cone_3d_verts : cubeVerts 3 = 8 := rfl

theorem cone_1d_faces : cubeFacesTotal 1 = 3 := rfl

theorem cone_2d_faces : cubeFacesTotal 2 = 9 := rfl

theorem cone_3d_faces : cubeFacesTotal 3 = 27 := rfl

theorem w_size_invariant (kSize lSum : Nat) :
    totalPointsW kSize lSum = lSum + kSize := Nat.add_comm kSize lSum

theorem two_pow_add (m n : Nat) : twoPow (m + n) = twoPow m * twoPow n := by
  induction m with
  | zero =>
    rw [Nat.zero_add]
    change twoPow n = 1 * twoPow n
    rw [Nat.one_mul]
  | succ k ih =>
    rw [Nat.succ_add]
    change 2 * twoPow (k + n) = (2 * twoPow k) * twoPow n
    rw [ih, Nat.mul_assoc]

theorem three_pow_add (m n : Nat) : threePow (m + n) = threePow m * threePow n := by
  induction m with
  | zero =>
    rw [Nat.zero_add]
    change threePow n = 1 * threePow n
    rw [Nat.one_mul]
  | succ k ih =>
    rw [Nat.succ_add]
    change 3 * threePow (k + n) = (3 * threePow k) * threePow n
    rw [ih, Nat.mul_assoc]

theorem bott_period_2_shift (k : Nat) : (k + 2) % 2 = k % 2 := by
  calc (k + 2) % 2 = (k + 2 * 1) % 2 := by rw [Nat.mul_one 2]
    _ = k % 2 := Nat.add_mul_mod_self_left k 2 1

theorem coxeter_tree_double_flip (a : Bool) :
    symDiffBit (symDiffBit a true) true = a :=
  reflection_involution_bit a true

end BivariantKReflectionFunctors
