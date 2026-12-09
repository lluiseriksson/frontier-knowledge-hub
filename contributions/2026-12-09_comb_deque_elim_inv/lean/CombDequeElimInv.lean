/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10963
  Fatourou et al. — Software-Combining Double-Ended Queue & Elimination Stack Invariants
  (20 theorems, Init-only).
-/

namespace CombDequeElimInv

def enqL (x : Int) (q : List Int) : List Int := x :: q

def enqR (x : Int) (q : List Int) : List Int := q ++ [x]

def deqL : List Int -> List Int
  | [] => []
  | _ :: xs => xs

def deqR (q : List Int) : List Int := (deqL q.reverse).reverse

def peekL : List Int -> Option Int
  | [] => none
  | x :: _ => some x

theorem enqL_len (x : Int) (q : List Int) : (enqL x q).length = q.length + 1 := rfl

theorem enqR_len (x : Int) (q : List Int) : (enqR x q).length = q.length + 1 := by
  unfold enqR
  rw [List.length_append]
  rfl

theorem deqL_nil : deqL [] = [] := rfl

theorem deqL_cons (x : Int) (xs : List Int) : deqL (x :: xs) = xs := rfl

theorem elim_left_pair (x : Int) (q : List Int) : deqL (enqL x q) = q := rfl

theorem elim_left_peek (x : Int) (q : List Int) : peekL (enqL x q) = some x := rfl

theorem deqL_len_le (q : List Int) : (deqL q).length <= q.length := by
  cases q with
  | nil => exact Nat.le_refl 0
  | cons _ xs => exact Nat.le_succ xs.length

theorem deqL_len_succ {q : List Int} {n : Nat} (h : q.length = n + 1) :
    (deqL q).length = n := by
  cases q with
  | nil => cases h
  | cons _ _ => exact Nat.succ.inj h

theorem enqL_rev_eq_enqR (x : Int) (q : List Int) :
    (enqL x q).reverse = enqR x q.reverse := by
  unfold enqL enqR
  exact List.reverse_cons

theorem enqR_rev_eq_enqL (x : Int) (q : List Int) :
    (enqR x q).reverse = enqL x q.reverse := by
  unfold enqR enqL
  rw [List.reverse_append]
  rfl

theorem deqR_rev_eq_deqL (q : List Int) : (deqR q).reverse = deqL q.reverse := by
  unfold deqR
  exact List.reverse_reverse (deqL q.reverse)

theorem deqR_nil : deqR [] = [] := rfl

theorem elim_right_pair (x : Int) (q : List Int) : deqR (enqR x q) = q := by
  unfold deqR
  rw [enqR_rev_eq_enqL, elim_left_pair, List.reverse_reverse]

theorem deqR_len_le (q : List Int) : (deqR q).length <= q.length := by
  unfold deqR
  rw [List.length_reverse, <- List.length_reverse (as := q)]
  exact deqL_len_le q.reverse

theorem deqR_len_succ {q : List Int} {n : Nat} (h : q.length = n + 1) :
    (deqR q).length = n := by
  unfold deqR
  rw [List.length_reverse]
  apply deqL_len_succ
  rw [List.length_reverse]
  exact h

theorem elim_double_left (x y : Int) (q : List Int) :
    deqL (deqL (enqL y (enqL x q))) = q := rfl

theorem elim_double_right (x y : Int) (q : List Int) :
    deqR (deqR (enqR y (enqR x q))) = q := by
  rw [elim_right_pair, elim_right_pair]

theorem comm_enqL_enqR (x y : Int) (q : List Int) :
    enqL x (enqR y q) = enqR y (enqL x q) := rfl

theorem deqL_comm_deqR (q : List Int) (x : Int) :
    deqL (enqR x (x :: q)) = enqR x q := rfl

theorem enqL_singleton_deqR (x : Int) : deqR [x] = [] := by
  have h : [x] = enqR x [] := rfl
  rw [h, elim_right_pair]

end CombDequeElimInv
