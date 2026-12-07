namespace ConvexPrototileDominoUndecidable

def convexTileCount (wangCount : Nat) : Nat := 6 * wangCount

def gsTileCount (wangCount : Nat) : Nat := 4 * wangCount

def lateralAddedVertices : Nat := 2 + 1

def horizontalAddedVertices : Nat := 2 + 2

def minPolygonsToTile : Nat := 5

def selfTilingHexFamilies : Nat := 3

def selfTilingPentFamilies : Nat := 15

def flatAngleDeg : Nat := 180

def minInnerAngleBound : Nat := 60

def totalSelfTilingLowGonClasses : Nat := selfTilingPentFamilies + selfTilingHexFamilies

def edgeMatches (c1 c2 : Nat) : Bool := c1 == c2

theorem convex_count_mul_six (n : Nat) :
    convexTileCount n = 6 * n := rfl

theorem convex_count_zero : convexTileCount 0 = 0 := rfl

theorem convex_count_one : convexTileCount 1 = 6 := rfl

theorem convex_count_add (a b : Nat) :
    convexTileCount (a + b) = convexTileCount a + convexTileCount b := by
  unfold convexTileCount
  exact Nat.mul_add 6 a b

theorem convex_vs_gs_diff (n : Nat) :
    convexTileCount n = gsTileCount n + 2 * n := by
  unfold convexTileCount gsTileCount
  rw [← Nat.add_mul]

theorem gs_le_convex (n : Nat) :
    gsTileCount n <= convexTileCount n := by
  rw [convex_vs_gs_diff]
  exact Nat.le_add_right (gsTileCount n) (2 * n)

theorem three_angles_gt_60_exceed_180 (a b c : Nat)
    (ha : 60 < a) (hb : 60 < b) (hc : 60 < c) :
    flatAngleDeg < a + b + c := by
  have ha1 : 61 <= a := ha
  have hb1 : 61 <= b := hb
  have hc1 : 61 <= c := hc
  have hsum : 61 + 61 + 61 <= a + b + c :=
    Nat.add_le_add (Nat.add_le_add ha1 hb1) hc1
  exact Nat.lt_of_lt_of_le (Nat.lt_succ_of_le (Nat.le_add_right 180 2)) hsum

theorem four_angles_gt_60_exceed_180 (a b c d : Nat)
    (ha : 60 < a) (hb : 60 < b) (hc : 60 < c) (hd : 60 < d) :
    flatAngleDeg < a + b + c + d := by
  have h3 : flatAngleDeg < a + b + c := three_angles_gt_60_exceed_180 a b c ha hb hc
  have _ := hd
  exact Nat.lt_of_lt_of_le h3 (Nat.le_add_right (a + b + c) d)

theorem two_acute_under_90_below_180 (a b : Nat) (ha : a < 90) (hb : b < 90) :
    a + b < flatAngleDeg := by
  have ha1 : a + 1 <= 90 := ha
  have hb1 : b + 1 <= 90 := hb
  have hs : a + 1 + (b + 1) <= 180 := Nat.add_le_add ha1 hb1
  have hrw : a + 1 + (b + 1) = a + b + 2 := by
    rw [Nat.add_assoc a 1 (b + 1), Nat.add_comm 1 (b + 1), ← Nat.add_assoc b 1 1, ← Nat.add_assoc a b 2]
  rw [hrw] at hs
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right (Nat.succ_pos 1)) hs

theorem non_supplementary_ne (a b : Nat) (h : a + b < flatAngleDeg) :
    a + b != flatAngleDeg := by
  cases heq : (a + b == flatAngleDeg) with
  | false =>
    change !(a + b == flatAngleDeg) = true
    rw [heq]
    rfl
  | true =>
    have hab : a + b = flatAngleDeg := Nat.eq_of_beq_eq_true heq
    rw [hab] at h
    exact False.elim (Nat.lt_irrefl flatAngleDeg h)

theorem lateral_added_is_three : lateralAddedVertices = 3 := rfl

theorem horizontal_added_is_four : horizontalAddedVertices = 4 := rfl

theorem total_added_per_pair :
    lateralAddedVertices + horizontalAddedVertices = 7 := rfl

theorem min_polygon_sides_ge_five : 5 <= minPolygonsToTile := Nat.le_refl 5

theorem seven_gon_gt_min_sides : minPolygonsToTile + 2 = 7 := rfl

theorem low_gon_tiling_families_count :
    totalSelfTilingLowGonClasses = 18 := rfl

theorem two_wang_tiles_yield_twelve : convexTileCount 2 = 12 := rfl

theorem cluster_monotone (n m : Nat) (h : n <= m) :
    convexTileCount n <= convexTileCount m := by
  unfold convexTileCount
  exact Nat.mul_le_mul_left 6 h

theorem self_edge_matches (c : Nat) : edgeMatches c c = true :=
  Nat.beq_refl c

theorem edge_match_symm (c1 c2 : Nat) :
    edgeMatches c1 c2 = edgeMatches c2 c1 := by
  unfold edgeMatches
  cases h1 : (c1 == c2) with
  | true =>
    have heq : c1 = c2 := Nat.eq_of_beq_eq_true h1
    have hrefl : (c2 == c2) = true := Nat.beq_refl c2
    rw [heq, hrefl]
  | false =>
    cases h2 : (c2 == c1) with
    | true =>
      have heq : c2 = c1 := Nat.eq_of_beq_eq_true h2
      have hrefl : (c1 == c1) = true := Nat.beq_refl c1
      rw [heq] at h1
      rw [hrefl] at h1
      exact h1.symm
    | false => rfl

end ConvexPrototileDominoUndecidable
