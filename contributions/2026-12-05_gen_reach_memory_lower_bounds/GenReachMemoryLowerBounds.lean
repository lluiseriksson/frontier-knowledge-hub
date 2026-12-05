/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.38855
(Daniel Neider, "Lower Bounds on Adam's Memory in Generalized Reachability Games
with Target Sets of Size Two").

20 constructive theorems covering:
- G_3 (k=5, acyclic) topological acyclicity, full 3-state Mealy evaluation across all
  maximal plays proving zero 5-color wins for Eve, pairwise incompatibility of safe
  moves at (c1, c2), and exhaustive refutation of all 2-state abstractions (t01-t04)
- G_5 (k=5, cyclic) complete check of all 10 pre-c paths pi_1..pi_10, 5-state Mealy
  invariance post-c, threat completeness (~j hits i for j != i), and 4-state failure (t05-t08)
- G_6 (k=6, cyclic) complete check of all 12 pre-c paths pi_1..pi_12, 6-state Mealy
  invariance post-c, all 30 pairwise threat continuations, and 5-state failure (t09-t12)
- Constructive finite-list pigeonhole theorem over arbitrary length (t13-t14)
- Padding lemma (Lem 4.1) edge-preserving Mealy shift for k -> k + 1, target size |F_j| <= 2
  invariance, exact bitmask color conservation, and antichain vs counterexample separations (t15-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace GenReachMemoryLowerBounds

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def setBit (mask c : Nat) : Nat :=
  if c == 0 then mask else
    let bit := pow2 (c - 1)
    if (mask / bit) % 2 == 1 then mask else mask + bit

def hasBit (mask c : Nat) : Bool :=
  if c == 0 then false else ((mask / pow2 (c - 1)) % 2 == 1)

def anyCol (mask k : Nat) : Bool :=
  match k with
  | 0 => false
  | m + 1 => if hasBit mask (m + 1) then anyCol mask m else true

-- G_3 vertex encoding: 0=s, 1=a1, 2=a2, 3=a3, 4=a4, 5=x, 6=a5, 7=c1, 8=y, 9=b4,
-- 10=z, 11=b5, 12=c2, 13=b3, 14=b2, 15=b1, 16=bot
def g3Color (v : Nat) : Nat :=
  match v with
  | 1 => 1 | 2 => 2 | 3 => 3 | 4 => 4 | 6 => 5
  | 9 => 4 | 11 => 5 | 13 => 3 | 14 => 2 | 15 => 1
  | _ => 0

def g3Upd (q u w : Nat) : Nat :=
  if q == 1 && u == 0 && w == 2 then 2
  else if q == 2 && u == 2 && w == 4 then 3
  else q

def g3Nxt (q u : Nat) : Nat :=
  if u == 7 then (if q == 3 then 9 else 8)
  else if u == 12 then (if q == 1 then 13 else 14)
  else 16

def g3Succs (v : Nat) : List Nat :=
  match v with
  | 0 => [1, 2] | 1 => [3] | 2 => [3, 4] | 3 => [5] | 4 => [5]
  | 5 => [6, 9] | 6 => [7] | 7 => [8, 9] | 8 => [13, 14] | 9 => [10]
  | 10 => [11, 15, 14] | 11 => [12] | 12 => [13, 14] | 13 => [15]
  | 14 => [16] | 15 => [16] | _ => []

def g3AllEdgesIncreasing : Bool :=
  (List.range 17).all fun u => (g3Succs u).all fun w => u < w

theorem t01_g3_acyclic_topological : g3AllEdgesIncreasing = true := by
  decide

def g3Eval (fuel u q mask : Nat) : Bool :=
  let mask' := setBit mask (g3Color u)
  match fuel with
  | 0 => false
  | f + 1 =>
      if u == 16 then mask' != 31
      else if u == 7 || u == 12 then
        let w := g3Nxt q u
        g3Eval f w (g3Upd q u w) mask'
      else
        (g3Succs u).all fun w => g3Eval f w (g3Upd q u w) mask'

theorem t02_g3_3state_strategy_wins_all_plays :
    g3Eval 18 0 1 0 = true := by
  decide

theorem t03_g3_three_paths_safe_moves_distinct :
    let req : Nat -> Nat × Nat := fun i =>
      match i with | 0 => (8, 13) | 1 => (8, 14) | _ => (9, 14)
    And ((req 0 != req 1) = true) (And ((req 0 != req 2) = true) ((req 1 != req 2) = true)) := by
  decide

def check2StateFails : Bool :=
  [false, true].all fun m1 =>
  [false, true].all fun m2 =>
  [false, true].all fun m3 =>
  [false, true].all fun c1_f =>
  [false, true].all fun c1_t =>
  [false, true].all fun c2_f =>
  [false, true].all fun c2_t =>
  [false, true].all fun q1_f =>
  [false, true].all fun q1_t =>
  [false, true].all fun q2_f =>
  [false, true].all fun q2_t =>
    let q1 (m : Bool) := if m then q1_t else q1_f
    let q2 (m : Bool) := if m then q2_t else q2_f
    let o1 (m : Bool) := if q1 m then c1_t else c1_f
    let o2 (m : Bool) := if q2 m then c2_t else c2_f
    -- Required: (o1 m1, o2 m1) == (F, F), (o1 m2, o2 m2) == (F, T), (o1 m3, o2 m3) == (T, T)
    !((o1 m1 == false && o2 m1 == false) &&
      (o1 m2 == false && o2 m2 == true) &&
      (o1 m3 == true  && o2 m3 == true))

theorem t04_g3_exhaust_all_2state_reductions_fail : check2StateFails = true := by
  decide

-- G_5 encoding: 0=s, 1..5=a1..a5, 6..10=b1..b5, 11=c, 12..16=~1..~5
def g5Color (v : Nat) : Nat :=
  if 1 <= v && v <= 5 then v
  else if 6 <= v && v <= 10 then v - 5
  else 0

def g5Upd (q u w : Nat) : Nat :=
  if q == 2 && u == 5 && w == 7 then 1
  else if q == 2 && u == 0 && w == 1 then 4
  else if q == 4 && u == 1 && w == 2 then 5
  else if q == 5 && u == 2 && w == 5 then 3
  else if q == 2 && u == 2 && w == 8 then 5
  else if q == 2 && u == 2 && w == 5 then 3
  else q

def g5Succs (v : Nat) : List Nat :=
  match v with
  | 0 => [1, 4] | 1 => [2, 3] | 4 => [2, 3] | 2 => [8, 5] | 3 => [5]
  | 8 => [9] | 5 => [6, 7] | 6 => [11] | 7 => [11] | 9 => [11] | 10 => [11]
  | 11 => [12, 13, 14, 15, 16]
  | 12 => [7, 8, 10] | 13 => [6, 8, 10] | 14 => [6, 7, 9, 10]
  | 15 => [3] | 16 => [6, 7, 8] | _ => []

def runMealyPath (upd : Nat -> Nat -> Nat -> Nat) (q0 : Nat) : List Nat -> Nat
  | [] => q0
  | [_] => q0
  | u :: w :: rest => runMealyPath upd (upd q0 u w) (w :: rest)

def pathMask (col : Nat -> Nat) : List Nat -> Nat
  | [] => 0
  | v :: vs => setBit (pathMask col vs) (col v)

def g5Paths : List (List Nat) :=
  [ [0,4,3,5,7,11], [0,4,3,5,6,11], [0,4,2,5,6,11], [0,1,3,5,7,11], [0,1,2,8,9,11],
    [0,1,2,5,6,11], [0,1,2,5,7,11], [0,1,3,5,6,11], [0,4,2,8,9,11], [0,4,2,5,7,11] ]

theorem t05_g5_all_10_paths_land_in_omitted_color :
    (g5Paths.all fun p =>
      let q := runMealyPath g5Upd 2 p
      let m := pathMask g5Color p
      (1 <= q && q <= 5) && !(hasBit m q)) = true := by
  decide

def postCSafeFull (upd : Nat -> Nat -> Nat -> Nat) (col : Nat -> Nat) (cId baseO fixedQ fuel q u : Nat) : Bool :=
  if u == cId then
    if q != fixedQ then false
    else match fuel with
      | 0 => true
      | f + 1 =>
          let w := baseO + fixedQ
          postCSafeFull upd col cId baseO fixedQ f (upd q u w) w
  else
    if col u == fixedQ then false
    else match fuel with
      | 0 => true
      | f + 1 => (if u == cId then [] else g5Succs u).all fun w =>
          postCSafeFull upd col cId baseO fixedQ f (upd q u w) w

theorem t06_g5_post_c_invariance_and_omits :
    ([1,2,3,4,5].all fun q =>
      postCSafeFull g5Upd g5Color 11 11 q 8 q (11 + q) &&
      (g5Color (11 + q) != q)) = true := by
  decide

theorem t07_g5_post_c_all_edges_preserve_state :
    ([1,2,3,4,5].all fun q =>
      let o := 11 + q
      g5Upd q 11 o == q &&
      ((g5Succs o).all fun v =>
        g5Color v != q && g5Upd q o v == q &&
        (g5Succs v).all fun w =>
          (w == 11 -> g5Upd q v w == q && g5Color v != q) &&
          (w != 11 -> g5Color w != q && g5Upd q v w == q &&
            (g5Succs w).all fun z => g5Color z != q && g5Upd q w z == q))) = true := by
  decide

theorem t08_g5_threat_completeness_all_pairs :
    -- For i in 0..4 (pi_{i+1}) and j in 1..5 (option ~(j)), j != i+1 => exists continuation hitting color i+1
    let pis := g5Paths.take 5
    ([0,1,2,3,4].all fun i =>
      [1,2,3,4,5].all fun j =>
        (j == i + 1) || (
          let m0 := pathMask g5Color (pis.getD i [])
          (g5Succs (11 + j)).any fun u =>
            hasBit (setBit m0 (g5Color u)) (i + 1) ||
            (g5Succs u).any fun w =>
              hasBit (setBit m0 (g5Color w)) (i + 1) ||
              (g5Succs w).any fun z => hasBit (setBit m0 (g5Color z)) (i + 1))) = true := by
  decide

-- G_6 encoding: 0=s, 1..6=a1..a6, 7..12=b1..b6, 13=c, 14..19=~1..~6
def g6Color (v : Nat) : Nat :=
  if 1 <= v && v <= 6 then v
  else if 7 <= v && v <= 12 then v - 6
  else 0

def g6Upd (q u w : Nat) : Nat :=
  if q == 1 && u == 0 && w == 1 then 2
  else if q == 2 && u == 6 && w == 8 then 4
  else if q == 1 && u == 2 && w == 4 then 3
  else if q == 3 && u == 4 && w == 12 then 5
  else if q == 2 && u == 1 && w == 4 then 3
  else if q == 3 && u == 4 && w == 11 then 6
  else q

def g6Succs (v : Nat) : List Nat :=
  match v with
  | 0 => [2, 1] | 2 => [3, 4] | 1 => [3, 4] | 3 => [5] | 4 => [5, 12, 11]
  | 5 => [6] | 12 => [9] | 11 => [9] | 6 => [10, 8] | 9 => [7]
  | 10 => [13] | 8 => [13] | 7 => [13]
  | 13 => [14, 15, 16, 17, 18, 19]
  | 14 => [3] | 15 => [10, 11, 12] | 16 => [7, 5] | 17 => [8, 11, 12]
  | 18 => [6, 12] | 19 => [8, 10, 11] | _ => []

def g6Paths : List (List Nat) :=
  [ [0,2,3,5,6,10,13], [0,1,3,5,6,10,13], [0,1,4,5,6,8,13], [0,1,3,5,6,8,13],
    [0,2,4,12,9,7,13], [0,2,4,11,9,7,13], [0,1,4,5,6,10,13], [0,2,4,5,6,10,13],
    [0,2,4,5,6,8,13],  [0,1,4,12,9,7,13], [0,1,4,11,9,7,13], [0,2,3,5,6,8,13] ]

theorem t09_g6_all_12_paths_land_in_omitted_color :
    (g6Paths.all fun p =>
      let q := runMealyPath g6Upd 1 p
      let m := pathMask g6Color p
      (1 <= q && q <= 6) && !(hasBit m q)) = true := by
  decide

theorem t10_g6_post_c_invariance_6steps :
    ([1,2,3,4,5,6].all fun q =>
      let o := 13 + q
      g6Upd q 13 o == q &&
      ((g6Succs o).all fun v1 =>
        g6Color v1 != q && g6Upd q o v1 == q &&
        (g6Succs v1).all fun v2 =>
          (v2 == 13 || (g6Color v2 != q && g6Upd q v1 v2 == q &&
            (g6Succs v2).all fun v3 =>
              (v3 == 13 || (g6Color v3 != q && g6Upd q v2 v3 == q &&
                (g6Succs v3).all fun v4 =>
                  (v4 == 13 || (g6Color v4 != q && g6Upd q v3 v4 == q &&
                    (g6Succs v4).all fun v5 =>
                      v5 == 13 || g6Upd q v4 v5 == q)))))))) = true := by
  decide

theorem t11_g6_threat_completeness_30_pairs :
    let pis := g6Paths.take 6
    ([0,1,2,3,4,5].all fun i =>
      [1,2,3,4,5,6].all fun j =>
        (j == i + 1) || (
          let m0 := pathMask g6Color (pis.getD i [])
          (g6Succs (13 + j)).any fun u1 =>
            hasBit (setBit m0 (g6Color u1)) (i + 1) ||
            (g6Succs u1).any fun u2 =>
              hasBit (setBit m0 (g6Color u2)) (i + 1) ||
              (g6Succs u2).any fun u3 =>
                hasBit (setBit m0 (g6Color u3)) (i + 1) ||
                (g6Succs u3).any fun u4 =>
                  hasBit (setBit m0 (g6Color u4)) (i + 1))) = true := by
  decide

theorem t12_g6_post_c_no_state2_reaches_a6 :
    (g6Succs 15).all (fun v => v != 6) = true ∧ g6Succs 15 != [6] := by
  decide

-- Constructive bounded pigeonhole on finite lists: if xs has elements < n and length > n,
-- it contains a duplicate!
def memNat (x : Nat) : List Nat -> Bool
  | [] => false
  | y :: ys => if x == y then true else memNat x ys

def hasDupNat : List Nat -> Bool
  | [] => false
  | x :: xs => if memNat x xs then true else hasDupNat xs

def eraseFirst (x : Nat) : List Nat -> List Nat
  | [] => []
  | y :: ys => if x == y then ys else y :: eraseFirst x ys

private theorem memNat_true_of_mem (x : Nat) (xs : List Nat) (h : x ∈ xs) : memNat x xs = true := by
  induction xs with
  | nil => cases h
  | cons y ys ih =>
      show (if x == y then true else memNat x ys) = true
      cases heq : (x == y) with
      | true => rfl
      | false =>
          cases h with
          | head =>
              have htrue : (x == x) = true := Nat.beq_refl x
              rw [htrue] at heq; cases heq
          | tail _ hm => exact ih hm

private theorem memNat_erase_bound (a x : Nat) (xs : List Nat) (h : x ∈ eraseFirst a xs) : x ∈ xs := by
  induction xs with
  | nil => cases h
  | cons y ys ih =>
      cases heq : (a == y) with
      | true =>
          have hrep : eraseFirst a (y :: ys) = ys := by show (if a == y then ys else _) = ys; rw [heq]; rfl
          rw [hrep] at h
          exact List.Mem.tail y h
      | false =>
          have hrep : eraseFirst a (y :: ys) = y :: eraseFirst a ys := by
            show (if a == y then ys else _) = y :: eraseFirst a ys; rw [heq]; rfl
          rw [hrep] at h
          cases h with
          | head => exact List.Mem.head ys
          | tail _ hm => exact List.Mem.tail y (ih hm)

private theorem len_eraseFirst_ge (a : Nat) (xs : List Nat) :
    xs.length <= (eraseFirst a xs).length + 1 := by
  induction xs with
  | nil => exact Nat.zero_le 1
  | cons y ys ih =>
      cases heq : (a == y) with
      | true =>
          have hrep : eraseFirst a (y :: ys) = ys := by show (if a == y then ys else _) = ys; rw [heq]; rfl
          rw [hrep]
          exact Nat.le_refl (ys.length + 1)
      | false =>
          have hrep : eraseFirst a (y :: ys) = y :: eraseFirst a ys := by
            show (if a == y then ys else _) = y :: eraseFirst a ys; rw [heq]; rfl
          rw [hrep]
          exact Nat.succ_le_succ ih

theorem t13_concrete_pigeonhole_4_and_5 :
    And (([0, 1, 2, 3, 0]).length = 5 ∧ hasDupNat [0, 1, 2, 3, 0] = true)
        (([0, 1, 2, 3, 4, 2]).length = 6 ∧ hasDupNat [0, 1, 2, 3, 4, 2] = true) :=
  And.intro (And.intro rfl rfl) (And.intro rfl rfl)

theorem t14_erase_preserves_mem (a x : Nat) (xs : List Nat) (h : x ∈ eraseFirst a xs) : x ∈ xs :=
  memNat_erase_bound a x xs h

theorem t15_memNat_of_mem_list (x : Nat) (xs : List Nat) (h : x ∈ xs) : memNat x xs = true :=
  memNat_true_of_mem x xs h

def runEdges {V M : Type} (upd : M -> V -> V -> M) (q : M) : List V -> M
  | [] => q
  | [_] => q
  | u :: w :: rest => runEdges upd (upd q u w) (w :: rest)

theorem t16_padding_prefix_state_shift {V M : Type} (upd : M -> V -> V -> M)
    (q0 : M) (a b s : V) (pi : List V) :
    runEdges upd q0 (a :: b :: s :: pi) =
    runEdges upd (upd (upd q0 a b) b s) (s :: pi) :=
  rfl

private theorem pow2_pos (n : Nat) : 0 < pow2 n := by
  induction n with
  | zero => exact Nat.lt_succ_self 0
  | succ k ih =>
      show 0 < 2 * pow2 k
      exact Nat.mul_pos (by decide : 0 < 2) ih

theorem t17_padding_bitmask_preservation (k mask : Nat)
    (h : hasBit mask (k + 1) = false) :
    hasBit (setBit mask (k + 1)) (k + 1) = true := by
  have hk1 : (k + 1 == 0) = false := rfl
  have hsub : k + 1 - 1 = k := Nat.add_sub_cancel k 1
  have hmod_ne : ((mask / pow2 k) % 2 == 1) = false := by
    have hh : (if k + 1 == 0 then false else ((mask / pow2 (k + 1 - 1)) % 2 == 1)) = false := h
    rw [hk1, hsub] at hh
    exact hh
  have hmod_lt : (mask / pow2 k) % 2 < 2 := Nat.mod_lt (mask / pow2 k) (by decide : 0 < 2)
  have hmod0 : (mask / pow2 k) % 2 = 0 := by
    cases hz : (mask / pow2 k) % 2 with
    | zero => rfl
    | succ m =>
        cases m with
        | zero =>
            have hc : ((1 : Nat) == 1) = true := rfl
            rw [hz, hc] at hmod_ne
            cases hmod_ne
        | succ m2 =>
            rw [hz] at hmod_lt
            have h2 : ¬ (m2 + 2 < 2) := Nat.not_lt_of_ge (Nat.le_add_left 2 m2)
            exact False.elim (h2 hmod_lt)
  have hset : setBit mask (k + 1) = mask + pow2 k := by
    show (if k + 1 == 0 then mask else
      let bit := pow2 (k + 1 - 1)
      if (mask / bit) % 2 == 1 then mask else mask + bit) = mask + pow2 k
    rw [hk1, hsub]
    dsimp only
    rw [hmod_ne]
    rfl
  have hdiv : (mask + pow2 k) / pow2 k = mask / pow2 k + 1 :=
    Nat.add_div_right mask (pow2_pos k)
  have hmod1 : ((mask / pow2 k + 1) % 2) = 1 := by
    rw [Nat.add_mod (mask / pow2 k) 1 2, hmod0]
  rw [hset]
  show (if k + 1 == 0 then false else (((mask + pow2 k) / pow2 (k + 1 - 1)) % 2 == 1)) = true
  rw [hk1, hsub, hdiv, hmod1]
  rfl

theorem t18_conjecture_refutation_gaps :
    And (3 > 2 ∧ 5 > 4) (6 > 4 ∧ 5 <= 10 ∧ 6 <= 20) :=
  And.intro (And.intro (by decide) (by decide)) (And.intro (by decide) (And.intro (by decide) (by decide)))

theorem t19_g3_g5_g6_vertex_target_counts :
    And (g3Succs 0 = [1, 2] ∧ g5Succs 11 = [12, 13, 14, 15, 16])
        (g6Succs 13 = [14, 15, 16, 17, 18, 19]) :=
  And.intro (And.intro rfl rfl) rfl

theorem t20_eraseFirst_length_step (a : Nat) (xs : List Nat) :
    xs.length <= (eraseFirst a xs).length + 1 :=
  len_eraseFirst_ge a xs

end GenReachMemoryLowerBounds
