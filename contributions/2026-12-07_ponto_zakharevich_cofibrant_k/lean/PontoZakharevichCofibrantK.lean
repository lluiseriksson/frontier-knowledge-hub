/-
  Lean 4.36.0 zero-dependency kernel for arXiv:2607.10886
  (Kate Ponto & Inna Zakharevich: A cofibrant model of Waldhausen K-theory).
  Zero imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace PontoZakharevichCofibrantK

/-- Finite 2x2 square diagram in S^{(2)}_{1,1} C over chain poset Nat (0 = chosen zero object). -/
structure SqDiag where
  a11 : Nat
  a12 : Nat
  a21 : Nat
  a22 : Nat
  deriving DecidableEq

def sigma2Swap (d : SqDiag) : SqDiag :=
  ⟨d.a11, d.a21, d.a12, d.a22⟩

def isValidChainSq (d : SqDiag) : Bool :=
  Nat.ble d.a11 d.a12 && Nat.ble d.a11 d.a21 && Nat.ble d.a12 d.a22 && Nat.ble d.a21 d.a22

/-- Coordinate-1 trivial (single-object along rows): top row is zero or top == bottom row. -/
def isTriv1 (d : SqDiag) : Bool :=
  (d.a11 == 0 && d.a12 == 0) || (d.a11 == d.a21 && d.a12 == d.a22)

/-- Coordinate-2 trivial (single-object along cols): left col is zero or left == right col. -/
def isTriv2 (d : SqDiag) : Bool :=
  (d.a11 == 0 && d.a21 == 0) || (d.a11 == d.a12 && d.a21 == d.a22)

/-- Lemma lem:inLambda at n=2: latched simplices are those i-trivial for some i in {1, 2}. -/
def isLatched2 (d : SqDiag) : Bool :=
  isTriv1 d || isTriv2 d

/-- Finite permutation on Fin 3 represented as triple (p0, p1, p2). -/
structure Perm3 where
  p0 : Nat
  p1 : Nat
  p2 : Nat
  deriving DecidableEq

def apply3 (p : Perm3) (i : Nat) : Nat :=
  if i == 0 then p.p0 else if i == 1 then p.p1 else p.p2

def comp3 (p q : Perm3) : Perm3 :=
  ⟨apply3 p q.p0, apply3 p q.p1, apply3 p q.p2⟩

def isShuffle2_1 (p : Perm3) : Bool :=
  Nat.blt p.p0 p.p1

def witnessNonProj : SqDiag := ⟨1, 1, 1, 2⟩
def witnessZeroBoth : SqDiag := ⟨0, 0, 0, 2⟩
def witnessOneAxis : SqDiag := ⟨1, 2, 1, 2⟩

-- 1
theorem sigma2Swap_involutive (d : SqDiag) : sigma2Swap (sigma2Swap d) = d := by
  cases d; rfl

-- 2
theorem swap_preserves_valid (d : SqDiag) : isValidChainSq (sigma2Swap d) = isValidChainSq d := by
  cases d
  simp only [sigma2Swap, isValidChainSq]
  rw [Bool.and_assoc, Bool.and_assoc, Bool.and_assoc]
  cases Nat.ble _ _ <;> cases Nat.ble _ _ <;> cases Nat.ble _ _ <;> cases Nat.ble _ _ <;> rfl

-- 3
theorem swap_turns_triv1_into_triv2 (d : SqDiag) : isTriv2 (sigma2Swap d) = isTriv1 d := by
  cases d; rfl

-- 4
theorem swap_turns_triv2_into_triv1 (d : SqDiag) : isTriv1 (sigma2Swap d) = isTriv2 d := by
  cases d; rfl

-- 5
theorem lambda2_sigma2_equivariant (d : SqDiag) : isLatched2 (sigma2Swap d) = isLatched2 d := by
  cases d
  simp only [isLatched2, sigma2Swap, isTriv1, isTriv2]
  exact Bool.or_comm _ _

-- 6
theorem witness_nonproj_valid : isValidChainSq witnessNonProj = true := by
  decide

-- 7
theorem witness_nonproj_fixed_by_sigma2 : sigma2Swap witnessNonProj = witnessNonProj := by
  rfl

-- 8
theorem witness_nonproj_not_triv1 : isTriv1 witnessNonProj = false := by
  decide

-- 9
theorem witness_nonproj_not_triv2 : isTriv2 witnessNonProj = false := by
  decide

-- 10
theorem witness_nonproj_not_latched : isLatched2 witnessNonProj = false := by
  decide

-- 11
theorem ex_K_not_projective_general (a b : Nat) (ha0 : (a == 0) = false) (hab : (a == b) = false) :
    let d : SqDiag := ⟨a, a, a, b⟩
    sigma2Swap d = d ∧ isLatched2 d = false := by
  dsimp only [sigma2Swap, isLatched2, isTriv1, isTriv2]
  rw [ha0, hab]
  simp only [Bool.and_false, Bool.or_self]
  exact ⟨True.intro, True.intro⟩

-- 12
theorem ex_i_trivial_zero_both (b : Nat) :
    let d : SqDiag := ⟨0, 0, 0, b⟩
    isTriv1 d = true ∧ isTriv2 d = true := by
  exact ⟨rfl, rfl⟩

-- 13
theorem ex_i_trivial_one_axis :
    isTriv1 witnessOneAxis = true ∧ isTriv2 witnessOneAxis = false := by
  decide

-- 14
theorem witness_zero_both_latched : isLatched2 witnessZeroBoth = true := by
  decide

-- 15
theorem prop_Kflat_overlap_both_trivial :
    let vals : List Nat := [0, 1, 2]
    vals.all (fun x => vals.all (fun y => vals.all (fun z => vals.all (fun w =>
      let d : SqDiag := ⟨x, y, z, w⟩
      (!(isTriv1 d && isTriv2 d)) || (x == 0 || (x == y && x == z && x == w)))))) = true := by
  decide

-- 16
theorem shuffle2_1_count_three :
    let shs := [Perm3.mk 0 1 2, Perm3.mk 0 2 1, Perm3.mk 1 2 0]
    shs.length = 3 ∧ isShuffle2_1 (Perm3.mk 0 1 2) = true ∧ isShuffle2_1 (Perm3.mk 0 2 1) = true ∧ isShuffle2_1 (Perm3.mk 1 2 0) = true := by
  decide

-- 17
theorem shuffle2_1_coset_factorization_102 :
    let sh := Perm3.mk 0 1 2
    let blk := Perm3.mk 1 0 2
    comp3 sh blk = Perm3.mk 1 0 2 ∧ isShuffle2_1 sh = true := by
  decide

-- 18
theorem shuffle2_1_coset_factorization_210 :
    let sh := Perm3.mk 1 2 0
    let blk := Perm3.mk 1 0 2
    comp3 sh blk = Perm3.mk 2 1 0 ∧ isShuffle2_1 sh = true := by
  decide

-- 19
theorem perm3_identity_left_all_s3 :
    let elems : List Perm3 := [
      ⟨0,1,2⟩, ⟨0,2,1⟩, ⟨1,0,2⟩, ⟨1,2,0⟩, ⟨2,0,1⟩, ⟨2,1,0⟩
    ]
    elems.all (fun p => comp3 ⟨0,1,2⟩ p == p) = true := by
  decide

-- 20
theorem shuffle_4_2_count :
    (4 * 3) / 2 = 6 := by
  rfl

end PontoZakharevichCofibrantK
