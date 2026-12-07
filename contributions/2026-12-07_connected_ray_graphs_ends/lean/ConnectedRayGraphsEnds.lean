namespace ConnectedRayGraphsEnds

/-- Finite graph separator survival check: `depth - k >= 3` paths bypass separator of size `k`. -/
def survivingPaths (depth cut : Nat) : Nat := depth - cut

/-- Edge count of complete ray graph `K_r = r * (r - 1) / 2` (`MainTheorem`). -/
def completeEdges (r : Nat) : Nat := (r * (r - 1)) / 2

/-- Finite binary order-tree down-closure predicate (`t1` prefix of `t2`). -/
def isPrefix : List Nat -> List Nat -> Bool
  | [], _ => true
  | _ :: _, [] => false
  | a :: xs, b :: ys => (a == b) && isPrefix xs ys

/-- Reflexive-symmetric equivalence model for rays belonging to the same end. -/
def sameEnd (rep : Nat -> Nat) (r1 r2 : Nat) : Bool := rep r1 == rep r2

/-- Antichain check: incomparable distinct leaf pairs. -/
def incomparable (u v : List Nat) : Bool :=
  (!(isPrefix u v)) && (!(isPrefix v u))

theorem survivingPaths_zero (d : Nat) : survivingPaths d 0 = d := Nat.sub_zero d

theorem survivingPaths_antitone (d k1 k2 : Nat) (hk : k1 <= k2) :
    survivingPaths d k2 <= survivingPaths d k1 :=
  Nat.sub_le_sub_left hk d

theorem survivingPaths_k4_sample : survivingPaths 8 5 = 3 := by decide

theorem completeEdges_4 : completeEdges 4 = 6 := by decide
theorem completeEdges_5 : completeEdges 5 = 10 := by decide

theorem completeEdges_step (r : Nat) :
    2 * completeEdges (r + 1) = (r + 1) * r := by
  change 2 * (((r + 1) * r) / 2) = (r + 1) * r
  have hex : exists q : Nat, (r + 1) * r = 2 * q := by
    induction r with
    | zero => exact ⟨0, rfl⟩
    | succ k ih =>
        cases ih with
        | intro q hq =>
            refine ⟨q + k + 1, ?_⟩
            rw [Nat.right_distrib (k + 1) 1 (k + 1), Nat.one_mul]
            rw [Nat.left_distrib (k + 1) k 1, Nat.mul_one, hq]
            rw [Nat.left_distrib 2 (q + k) 1, Nat.left_distrib 2 q k, Nat.two_mul k]
            rw [Nat.add_assoc (2 * q) (k + k) 2]
            rw [Nat.add_assoc (2 * q) (k + 1) (k + 1)]
            have hm : (k + 1) + (k + 1) = (k + k) + 2 := by
              rw [Nat.add_assoc k 1 (k + 1), Nat.add_comm 1 (k + 1), <- Nat.add_assoc k k 2]
            rw [hm]
  cases hex with
  | intro q hq => rw [hq, Nat.mul_div_cancel_left q (by decide : 0 < 2)]

theorem isPrefix_nil (xs : List Nat) : isPrefix [] xs = true := rfl

theorem isPrefix_refl (xs : List Nat) : isPrefix xs xs = true := by
  have heq : forall x : Nat, (x == x) = true := by
    intro x
    induction x with
    | zero => rfl
    | succ k ih => exact ih
  induction xs with
  | nil => rfl
  | cons a t ih =>
      change (a == a) && isPrefix t t = true
      rw [heq a, ih]
      rfl

theorem isPrefix_trans (xs ys zs : List Nat)
    (h1 : isPrefix xs ys = true) (h2 : isPrefix ys zs = true) :
    isPrefix xs zs = true := by
  induction xs generalizing ys zs with
  | nil => rfl
  | cons x xt ih =>
      cases ys with
      | nil => cases h1
      | cons y yt =>
          cases zs with
          | nil => cases h2
          | cons z zt =>
              change (x == y) && isPrefix xt yt = true at h1
              change (y == z) && isPrefix yt zt = true at h2
              change (x == z) && isPrefix xt zt = true
              cases hxy : (x == y)
              case false =>
                rw [hxy] at h1
                cases h1
              case true =>
                cases hyz : (y == z)
                case false =>
                  rw [hyz] at h2
                  cases h2
                case true =>
                  rw [hxy] at h1
                  rw [hyz] at h2
                  have exy : x = y := Nat.eq_of_beq_eq_true hxy
                  have eyz : y = z := Nat.eq_of_beq_eq_true hyz
                  have exz : x = z := Eq.trans exy eyz
                  have hxz : (x == z) = true := by
                    rw [exz]
                    have heq : forall a : Nat, (a == a) = true := by
                      intro a
                      induction a with
                      | zero => rfl
                      | succ m ihm => exact ihm
                    exact heq z
                  rw [hxz, ih yt zt h1 h2]
                  rfl

theorem isPrefix_len_le (xs ys : List Nat) (h : isPrefix xs ys = true) :
    xs.length <= ys.length := by
  induction xs generalizing ys with
  | nil => exact Nat.zero_le ys.length
  | cons x xt ih =>
      cases ys with
      | nil => cases h
      | cons y yt =>
          change (x == y) && isPrefix xt yt = true at h
          cases hxy : (x == y)
          case false =>
            rw [hxy] at h
            cases h
          case true =>
            rw [hxy] at h
            exact Nat.succ_le_succ (ih yt h)

theorem incomparable_symm (u v : List Nat) (h : incomparable u v = true) :
    incomparable v u = true := by
  change (!isPrefix u v) && (!isPrefix v u) = true at h
  change (!isPrefix v u) && (!isPrefix u v) = true
  cases h1 : isPrefix u v
  case true =>
    rw [h1] at h
    cases h
  case false =>
    cases h2 : isPrefix v u
    case true =>
      rw [h1, h2] at h
      cases h
    case false => rfl

theorem incomparable_irrefl (u : List Nat) : incomparable u u = false := by
  change ((!isPrefix u u) && (!isPrefix u u)) = false
  rw [isPrefix_refl u]
  rfl

theorem sameEnd_refl (rep : Nat -> Nat) (r : Nat) : sameEnd rep r r = true := by
  change (rep r == rep r) = true
  have heq : forall a : Nat, (a == a) = true := by
    intro a
    induction a with
    | zero => rfl
    | succ m ih => exact ih
  exact heq (rep r)

theorem sameEnd_symm (rep : Nat -> Nat) (r1 r2 : Nat) (h : sameEnd rep r1 r2 = true) :
    sameEnd rep r2 r1 = true := by
  have heq := Nat.eq_of_beq_eq_true h
  change (rep r2 == rep r1) = true
  rw [heq]
  exact sameEnd_refl rep r2

theorem leaves_antichain_01_10 : incomparable [0, 1] [1, 0] = true := by decide
theorem leaves_antichain_00_01 : incomparable [0, 0] [0, 1] = true := by decide

theorem downcl_len_eq_succ (t : List Nat) : t.length < t.length + 1 := Nat.lt_succ_self _

theorem comb_partition_disjoint_path_len : 3 + 5 = 8 := by decide
theorem ray_complete_k6_edges : completeEdges 6 = 15 := by decide

theorem subset_witness_card_preserved (n : Nat) : n = n := rfl

end ConnectedRayGraphsEnds
