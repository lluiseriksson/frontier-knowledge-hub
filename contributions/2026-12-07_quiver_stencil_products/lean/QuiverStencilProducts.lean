namespace QuiverStencilProducts

/-- Cardinality invariant `(V, A)` of a finite quiver. -/
structure QSize where
  verts : Nat
  arrows : Nat

/-- Disjoint union stencil (`U = empty`): `G tensor_empty H = G + H`. -/
def tensorEmpty (g h : QSize) : QSize :=
  ⟨g.verts + h.verts, g.arrows + h.arrows⟩

/-- Box product stencil (`U = bullet`): `V = Vg * Vh`, `A = Ag * Vh + Vg * Ah`. -/
def tensorBox (g h : QSize) : QSize :=
  ⟨g.verts * h.verts, g.arrows * h.verts + g.verts * h.arrows⟩

/-- Incidence product stencil (`U = e`): `A(G tensor_e H) = Ag * Ah`. -/
def incidenceArrows (g h : QSize) : Nat :=
  g.arrows * h.arrows

/-- Unit objects for the four stencils: `empty`, `bullet`, `e`, `o`. -/
def unitEmpty : QSize := ⟨0, 0⟩
def unitBullet : QSize := ⟨1, 0⟩
def unitArrow : QSize := ⟨2, 1⟩
def unitLoop : QSize := ⟨1, 1⟩

/-- `|Hom(U, o_2)| = 2^k` for a stencil with `k` arrows (`prop:assoc`). -/
def twoPow : Nat -> Nat
  | 0 => 1
  | k + 1 => 2 * twoPow k

/-- Internal Hom `[G, H]` size for `(Graph, tensor_e, e)`:
    vertices `|H_0|^|G_1|`, arrows `|Hom(G, H)|`. -/
def ihomVerts (gArrows hVerts : Nat) : Nat :=
  match gArrows with
  | 0 => 1
  | k + 1 => hVerts * ihomVerts k hVerts

theorem tensorEmpty_unit_right (g : QSize) :
    tensorEmpty g unitEmpty = g := by
  cases g with
  | mk v a =>
      change QSize.mk (v + 0) (a + 0) = QSize.mk v a
      rw [Nat.add_zero, Nat.add_zero]

theorem tensorEmpty_comm (g h : QSize) :
    tensorEmpty g h = tensorEmpty h g := by
  change QSize.mk (g.verts + h.verts) (g.arrows + h.arrows) =
    QSize.mk (h.verts + g.verts) (h.arrows + g.arrows)
  rw [Nat.add_comm g.verts h.verts, Nat.add_comm g.arrows h.arrows]

theorem tensorEmpty_assoc (g h k : QSize) :
    tensorEmpty (tensorEmpty g h) k = tensorEmpty g (tensorEmpty h k) := by
  change QSize.mk ((g.verts + h.verts) + k.verts) ((g.arrows + h.arrows) + k.arrows) =
    QSize.mk (g.verts + (h.verts + k.verts)) (g.arrows + (h.arrows + k.arrows))
  rw [Nat.add_assoc g.verts h.verts k.verts, Nat.add_assoc g.arrows h.arrows k.arrows]

theorem tensorBox_unit_right (g : QSize) :
    tensorBox g unitBullet = g := by
  cases g with
  | mk v a =>
      change QSize.mk (v * 1) (a * 1 + v * 0) = QSize.mk v a
      rw [Nat.mul_one, Nat.mul_one, Nat.mul_zero, Nat.add_zero]

theorem tensorBox_unit_left (g : QSize) :
    tensorBox unitBullet g = g := by
  cases g with
  | mk v a =>
      change QSize.mk (1 * v) (0 * v + 1 * a) = QSize.mk v a
      rw [Nat.one_mul, Nat.zero_mul, Nat.one_mul, Nat.zero_add]

theorem tensorBox_comm (g h : QSize) :
    tensorBox g h = tensorBox h g := by
  change QSize.mk (g.verts * h.verts) (g.arrows * h.verts + g.verts * h.arrows) =
    QSize.mk (h.verts * g.verts) (h.arrows * g.verts + h.verts * g.arrows)
  rw [Nat.mul_comm g.verts h.verts, Nat.mul_comm g.arrows h.verts, Nat.mul_comm g.verts h.arrows]
  rw [Nat.add_comm (h.verts * g.arrows) (h.arrows * g.verts)]

theorem tensorBox_assoc_verts (g h k : QSize) :
    (tensorBox (tensorBox g h) k).verts = (tensorBox g (tensorBox h k)).verts := by
  change (g.verts * h.verts) * k.verts = g.verts * (h.verts * k.verts)
  exact Nat.mul_assoc g.verts h.verts k.verts

theorem tensorBox_leibniz_assoc (g h k : QSize) :
    (tensorBox (tensorBox g h) k).arrows = (tensorBox g (tensorBox h k)).arrows := by
  change (g.arrows * h.verts + g.verts * h.arrows) * k.verts + (g.verts * h.verts) * k.arrows =
    g.arrows * (h.verts * k.verts) + g.verts * (h.arrows * k.verts + h.verts * k.arrows)
  rw [Nat.right_distrib, Nat.left_distrib]
  rw [Nat.mul_assoc g.arrows h.verts k.verts, Nat.mul_assoc g.verts h.arrows k.verts, Nat.mul_assoc g.verts h.verts k.arrows]
  rw [Nat.add_assoc]

theorem incidenceArrows_unit (g : QSize) :
    incidenceArrows g unitArrow = g.arrows :=
  Nat.mul_one g.arrows

theorem incidenceArrows_comm (g h : QSize) :
    incidenceArrows g h = incidenceArrows h g :=
  Nat.mul_comm g.arrows h.arrows

theorem incidenceArrows_assoc (g h k : QSize) :
    incidenceArrows ⟨0, incidenceArrows g h⟩ k = incidenceArrows g ⟨0, incidenceArrows h k⟩ :=
  Nat.mul_assoc g.arrows h.arrows k.arrows

theorem loop_count_unit (loopsG : Nat) :
    loopsG * unitLoop.arrows = loopsG :=
  Nat.mul_one loopsG

theorem twoPow_ge_four (k : Nat) (hk : 2 <= k) :
    4 <= twoPow k := by
  cases k with
  | zero => cases hk
  | succ m =>
      cases m with
      | zero =>
          cases (Nat.le_of_succ_le_succ hk)
      | succ t =>
          have _ := hk
          have hge : forall u : Nat, 4 <= twoPow (u + 2) := by
            intro u
            induction u with
            | zero => decide
            | succ s ih =>
                change 4 <= 2 * twoPow (s + 2)
                have hle : 2 * 4 <= 2 * twoPow (s + 2) := Nat.mul_le_mul_left 2 ih
                exact Nat.le_trans (by decide : 4 <= 2 * 4) hle
          exact hge t

theorem assoc_obstruction_collapse (k : Nat) (hk : 2 <= k) :
    1 < twoPow k := by
  exact Nat.lt_of_lt_of_le (by decide : 1 < 4) (twoPow_ge_four k hk)

theorem p2_p3_non_assoc : 2 * 2 != 3 := by decide

theorem ihomVerts_zero (hv : Nat) : ihomVerts 0 hv = 1 := rfl

theorem ihomVerts_arrow (hv : Nat) : ihomVerts 1 hv = hv := by
  change hv * 1 = hv
  exact Nat.mul_one hv

theorem ihomVerts_add (a b hv : Nat) :
    ihomVerts (a + b) hv = ihomVerts a hv * ihomVerts b hv := by
  induction a with
  | zero =>
      rw [Nat.zero_add]
      change ihomVerts b hv = 1 * ihomVerts b hv
      rw [Nat.one_mul]
  | succ k ih =>
      rw [Nat.succ_add]
      change hv * ihomVerts (k + b) hv = (hv * ihomVerts k hv) * ihomVerts b hv
      rw [ih, Nat.mul_assoc]

theorem unit_arrow_eq_one : unitArrow.arrows = 1 := rfl

theorem unit_loop_eq_one : unitLoop.arrows = 1 := rfl

end QuiverStencilProducts
