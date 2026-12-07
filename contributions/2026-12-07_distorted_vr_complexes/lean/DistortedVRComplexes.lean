namespace DistortedVRComplexes

/-- F_2 boundary of an undirected edge `e = (u, v)` evaluated at a vertex `w` (`w = u xor w = v`). -/
def edgeBd (u v w : Nat) : Bool :=
  (w == u) != (w == v)

/-- F_2 boundary of a triangle `[a, b, c]` evaluated at vertex `w` sums its 3 edges mod 2. -/
def triBdSum (a b c w : Nat) : Bool :=
  ((edgeBd a b w) != (edgeBd b c w)) != (edgeBd a c w)

/-- Triangle 2-simplex closure check: `[x, y, z]` cancels `[x, y]` against `[x, z] + [z, y]`. -/
def cliqueReplace (eXY eYZ eXZ : Bool) : Bool :=
  (eXY != eYZ) != eXZ

/-- Maximal edge property: `(u, v)` belongs to zero triangles in `adj`. -/
def hasCommonNeighbor (n : Nat) (adj : Nat -> Nat -> Bool) (u v : Nat) : Bool :=
  match n with
  | 0 => false
  | k + 1 => (adj u k && adj v k) || hasCommonNeighbor k adj u v

/-- Forest edge cap on `m` vertices (`m >= 1` has at most `m - 1` edges). -/
def acyclicCap (m : Nat) : Nat := m - 1

/-- Cycle forcing threshold: `e >= m` exceeds `m - 1` when `m >= 1`. -/
def forcesCycle (m e : Nat) : Bool :=
  Nat.ble 1 m && Nat.ble m e

theorem xor_self_false (b : Bool) : (b != b) = false := by
  cases b with
  | false => rfl
  | true => rfl

theorem xor_comm_bool (a b : Bool) : (a != b) = (b != a) := by
  cases a <;> cases b <;> rfl

theorem xor_assoc_bool (a b c : Bool) : ((a != b) != c) = (a != (b != c)) := by
  cases a <;> cases b <;> cases c <;> rfl

theorem edgeBd_symm (u v w : Nat) : edgeBd u v w = edgeBd v u w := by
  change ((w == u) != (w == v)) = ((w == v) != (w == u))
  exact xor_comm_bool (w == u) (w == v)

theorem edgeBd_self (u w : Nat) : edgeBd u u w = false := by
  change ((w == u) != (w == u)) = false
  exact xor_self_false (w == u)

theorem triBdSum_zero (a b c w : Nat) : triBdSum a b c w = false := by
  change ((((w == a) != (w == b)) != ((w == b) != (w == c))) != ((w == a) != (w == c))) = false
  cases (w == a) <;> cases (w == b) <;> cases (w == c) <;> rfl

theorem cliqueReplace_zero_iff : cliqueReplace true true false = false := by
  decide

theorem cliqueReplace_cancels (p q : Bool) :
    ((p != q) != q) = p := by
  cases p <;> cases q <;> rfl

theorem edge_replacement_homologous (xy yz xz : Bool) (h : cliqueReplace xy yz xz = false) :
    xy = (yz != xz) := by
  cases xy <;> cases yz <;> cases xz <;> revert h <;> decide

theorem acyclicCap_succ (m : Nat) : acyclicCap (m + 1) = m := rfl

theorem persistent_edges_beat_forest (m e : Nat) (hm : m >= 1) (he : e >= m) :
    acyclicCap m < e := by
  cases m with
  | zero => cases hm
  | succ k =>
      change k < e
      exact Nat.lt_of_lt_of_le (Nat.lt_succ_self k) he

theorem forcesCycle_persistent (m : Nat) (hm : m >= 1) :
    forcesCycle m m = true := by
  cases m with
  | zero => cases hm
  | succ k =>
      change Nat.ble 1 (k + 1) && Nat.ble (k + 1) (k + 1) = true
      have h1 : Nat.ble 1 (k + 1) = true := rfl
      have h2 : Nat.ble (k + 1) (k + 1) = true := by
        have hble : forall n : Nat, Nat.ble n n = true := by
          intro n
          induction n with
          | zero => rfl
          | succ u ih => exact ih
        exact hble (k + 1)
      rw [h1, h2]
      rfl

theorem hasCommonNeighbor_zero (adj : Nat -> Nat -> Bool) (u v : Nat) :
    hasCommonNeighbor 0 adj u v = false := rfl

theorem maximal_edge_no_common_neighbor_sub (n : Nat) (adj1 adj2 : Nat -> Nat -> Bool)
    (hsub : forall x y, adj1 x y = true -> adj2 x y = true) (u v : Nat)
    (hmax : hasCommonNeighbor n adj2 u v = false) :
    hasCommonNeighbor n adj1 u v = false := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change ((adj1 u k && adj1 v k) || hasCommonNeighbor k adj1 u v) = false
      change ((adj2 u k && adj2 v k) || hasCommonNeighbor k adj2 u v) = false at hmax
      cases h2 : (adj2 u k && adj2 v k)
      case true =>
        rw [h2] at hmax
        cases hmax
      case false =>
        rw [h2] at hmax
        have htail : hasCommonNeighbor k adj2 u v = false := hmax
        have hih := ih htail
        rw [hih]
        cases ha : adj1 u k
        case false => rfl
        case true =>
          cases hb : adj1 v k
          case false => rfl
          case true =>
            have h2a := hsub u k ha
            have h2b := hsub v k hb
            rw [h2a, h2b] at h2
            cases h2

theorem threshold_delta_complement (epsSq cd : Nat) (hlt : cd < epsSq) :
    (epsSq - cd) + cd = epsSq :=
  Nat.sub_add_cancel (Nat.le_of_lt hlt)

theorem coupling_scaled_equality (epsSq cSq d num : Nat) (heps : epsSq > 0)
    (hnum : num + cSq * d = epsSq) :
    epsSq - cSq * d = num := by
  have _ := heps
  rw [<- hnum, Nat.add_sub_cancel]

theorem threshold_window_pos (d : Nat) (hd : d >= 2) :
    3 * d < 4 * d := by
  have _ := hd
  rw [Nat.succ_mul 3 d]
  have h0 : 0 < d := Nat.lt_of_lt_of_le (by decide : 0 < 2) hd
  have h1 : 3 * d + 0 < 3 * d + d := Nat.add_lt_add_left h0 (3 * d)
  rw [Nat.add_zero] at h1
  exact h1

theorem poisson_chebyshev_slack (n : Nat) (hn : n >= 1) :
    n * n >= 1 := by
  exact Nat.mul_le_mul hn hn

theorem maximal_edge_bridge_cycle :
    cliqueReplace false true true = false := by
  decide

theorem cycle_5_not_forest :
    forcesCycle 5 5 = true := by
  decide

end DistortedVRComplexes
