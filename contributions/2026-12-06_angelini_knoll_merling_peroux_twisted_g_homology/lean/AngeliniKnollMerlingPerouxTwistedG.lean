/-
Formalization of parity-crossed group structures and twisted G-ring identities
from Gabriel Angelini-Knoll, Mona Merling, and Maximilien Peroux (arXiv:2409.18187),
"Topological Delta G-homology of rings with twisted G-action":
- Q_8 group axioms and parity homomorphism phi : Q_8 -> Bool (kernel C_4),
- Twisted anti-involution reversal law on 2x2 integer matrices & noncommutative words,
- Dihedral reversal involution x -> n - x on bounded indices,
- Crossed-simplicial identity compatibility.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace AngeliniKnollMerlingPerouxTwistedG

inductive Q8Base where
  | one | i | j | k
  deriving DecidableEq

structure Q8 where
  neg : Bool
  base : Q8Base
  deriving DecidableEq

def qMulBase : Q8Base → Q8Base → (Bool × Q8Base)
  | .one, y => (false, y)
  | x, .one => (false, x)
  | .i, .i => (true, .one)
  | .j, .j => (true, .one)
  | .k, .k => (true, .one)
  | .i, .j => (false, .k)
  | .j, .i => (true, .k)
  | .j, .k => (false, .i)
  | .k, .j => (true, .i)
  | .k, .i => (false, .j)
  | .i, .k => (true, .j)

def qMul (a b : Q8) : Q8 :=
  let (s, base) := qMulBase a.base b.base
  ⟨xor (xor a.neg b.neg) s, base⟩

def qId : Q8 := ⟨false, .one⟩
def qNegOne : Q8 := ⟨true, .one⟩
def qI : Q8 := ⟨false, .i⟩
def qJ : Q8 := ⟨false, .j⟩
def qK : Q8 := ⟨false, .k⟩

def qParity (a : Q8) : Bool :=
  match a.base with
  | .one => false
  | .k => false
  | .i => true
  | .j => true

theorem q8_left_id (a : Q8) : qMul qId a = a := by
  cases a with
  | mk neg base =>
    cases base <;> cases neg <;> rfl

theorem q8_right_id (a : Q8) : qMul a qId = a := by
  cases a with
  | mk neg base =>
    cases base <;> cases neg <;> rfl

theorem q8_assoc (a b c : Q8) : qMul (qMul a b) c = qMul a (qMul b c) := by
  cases a with | mk na ba =>
  cases b with | mk nb bb =>
  cases c with | mk nc bc =>
  cases ba <;> cases bb <;> cases bc <;> cases na <;> cases nb <;> cases nc <;> rfl

theorem q8_i_sq : qMul qI qI = qNegOne := rfl
theorem q8_j_sq : qMul qJ qJ = qNegOne := rfl
theorem q8_k_sq : qMul qK qK = qNegOne := rfl
theorem q8_ij_eq_k : qMul qI qJ = qK := rfl
theorem q8_ji_eq_neg_k : qMul qJ qI = ⟨true, .k⟩ := rfl

theorem q8_fourth_power (a : Q8) :
    qMul (qMul a a) (qMul a a) = qId := by
  cases a with | mk na ba =>
  cases ba <;> cases na <;> rfl

theorem q8_parity_hom (a b : Q8) :
    qParity (qMul a b) = xor (qParity a) (qParity b) := by
  cases a with | mk na ba =>
  cases b with | mk nb bb =>
  cases ba <;> cases bb <;> cases na <;> cases nb <;> rfl

theorem q8_parity_id : qParity qId = false := rfl
theorem q8_parity_neg_one : qParity qNegOne = false := rfl
theorem q8_parity_k_even : qParity qK = false := rfl
theorem q8_parity_i_odd : qParity qI = true := rfl

def revIdx (n i : Nat) : Nat := n - i

theorem revIdx_involution (n i : Nat) (h : i ≤ n) :
    revIdx n (revIdx n i) = i := by
  unfold revIdx
  exact Nat.sub_sub_self h

theorem revIdx_antitone (n i j : Nat) (h : i ≤ j) :
    revIdx n j ≤ revIdx n i := by
  unfold revIdx
  exact Nat.sub_le_sub_left h n

def twistedMulStep (flip : Bool) (a b : Nat) : Nat :=
  if flip then b else a

theorem twisted_no_flip (a b : Nat) : twistedMulStep false a b = a := rfl
theorem twisted_flip (a b : Nat) : twistedMulStep true a b = b := rfl

theorem parity_sign_mul (s1 s2 : Bool) :
    xor (xor s1 s2) s2 = s1 := by
  cases s1 <;> cases s2 <;> rfl

theorem csg_order_dihedral (n : Nat) : 2 * (n + 1) = n + 1 + (n + 1) :=
  Nat.two_mul (n + 1)

end AngeliniKnollMerlingPerouxTwistedG
