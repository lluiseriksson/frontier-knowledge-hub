/-
  arXiv:2612.10793 — Binary 3-VASS Path Guard Composition & Reachability Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace VassGuardComposition

def maxI (a b : Int) : Int := if _ : a <= b then b else a

def compGuard (g1 g2 eff1 : Int) : Int := maxI g1 (g2 - eff1)

def reachTarget (x eff : Int) : Int := x + eff

def unarySize (qCnt eCnt wMax : Int) : Int := 2 + qCnt + eCnt * (1 + wMax)

theorem maxI_comm (a b : Int) : maxI a b = maxI b a := by
  unfold maxI
  match (inferInstance : Decidable (a <= b)) with
  | isTrue hab =>
    rw [dite_eq_left hab]
    match (inferInstance : Decidable (b <= a)) with
    | isTrue hba => rw [dite_eq_left hba]; exact Int.le_antisymm hba hab
    | isFalse hba => rw [dite_eq_right hba]
  | isFalse hab =>
    rw [dite_eq_right hab]
    match (inferInstance : Decidable (b <= a)) with
    | isTrue hba => rw [dite_eq_left hba]
    | isFalse hba =>
      rw [dite_eq_right hba]
      match Int.le_total a b with
      | Or.inl h => exact False.elim (hab h)
      | Or.inr h => exact False.elim (hba h)

theorem maxI_ge_left (a b : Int) : a <= maxI a b := by
  unfold maxI
  match (inferInstance : Decidable (a <= b)) with
  | isTrue h => rw [dite_eq_left h]; exact h
  | isFalse h => rw [dite_eq_right h]; exact Int.le_refl a

theorem maxI_ge_right (a b : Int) : b <= maxI a b := by
  rw [maxI_comm]
  exact maxI_ge_left b a

theorem maxI_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    maxI a1 b1 <= maxI a2 b2 := by
  unfold maxI
  match (inferInstance : Decidable (a1 <= b1)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_trans hb (maxI_ge_right a2 b2)
  | isFalse h => rw [dite_eq_right h]; exact Int.le_trans ha (maxI_ge_left a2 b2)

theorem compGuard_ge_first (g1 g2 eff1 : Int) : g1 <= compGuard g1 g2 eff1 :=
  maxI_ge_left g1 (g2 - eff1)

theorem compGuard_ge_second_adj (g1 g2 eff1 : Int) : g2 - eff1 <= compGuard g1 g2 eff1 :=
  maxI_ge_right g1 (g2 - eff1)

theorem compGuard_enables_second {x g1 g2 eff1 : Int} (hx : compGuard g1 g2 eff1 <= x) :
    g2 <= reachTarget x eff1 := by
  unfold reachTarget
  have hs := Int.le_trans (compGuard_ge_second_adj g1 g2 eff1) hx
  have ha := Int.add_le_add_right hs eff1
  rw [Int.sub_add_cancel] at ha
  exact ha

theorem compGuard_nonneg {g1 g2 eff1 : Int} (hg1 : 0 <= g1) : 0 <= compGuard g1 g2 eff1 :=
  Int.le_trans hg1 (compGuard_ge_first g1 g2 eff1)

theorem compGuard_mono_g {a1 a2 b1 b2 eff1 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    compGuard a1 b1 eff1 <= compGuard a2 b2 eff1 :=
  maxI_mono ha (Int.sub_le_sub_right hb eff1)

theorem compGuard_anti_eff {g1 g2 e1 e2 : Int} (he : e1 <= e2) :
    compGuard g1 g2 e2 <= compGuard g1 g2 e1 := by
  unfold compGuard
  have hs : g2 - e2 <= g2 - e1 := by
    rw [@Int.sub_eq_add_neg g2 e2, @Int.sub_eq_add_neg g2 e1]
    exact Int.add_le_add_left (Int.neg_le_neg he) g2
  exact maxI_mono (Int.le_refl g1) hs

theorem compGuard_zero_second {g1 eff1 : Int} (hg1 : 0 <= g1) (he : 0 <= eff1) :
    compGuard g1 0 eff1 = g1 := by
  unfold compGuard maxI
  have hle : 0 - eff1 <= g1 := by
    rw [Int.zero_sub]
    exact Int.le_trans (Int.neg_nonpos_of_nonneg he) hg1
  match (inferInstance : Decidable (g1 <= 0 - eff1)) with
  | isTrue h => rw [dite_eq_left h]; exact Int.le_antisymm hle h
  | isFalse h => rw [dite_eq_right h]

theorem reachTarget_compose (x e1 e2 : Int) :
    reachTarget (reachTarget x e1) e2 = reachTarget x (e1 + e2) :=
  Int.add_assoc x e1 e2

theorem reachTarget_zero_eff (x : Int) : reachTarget x 0 = x := Int.add_zero x

theorem reachTarget_nonneg {x g eff : Int} (hxg : g <= x) (hg : 0 <= g) (he : 0 <= eff) :
    0 <= reachTarget x eff :=
  Int.add_nonneg (Int.le_trans hg hxg) he

theorem reachTarget_mono {x1 x2 e1 e2 : Int} (hx : x1 <= x2) (he : e1 <= e2) :
    reachTarget x1 e1 <= reachTarget x2 e2 := Int.add_le_add hx he

theorem unarySize_ge_two {q e w : Int} (hq : 0 <= q) (he : 0 <= e) (hw : 0 <= w) :
    2 <= unarySize q e w := by
  unfold unarySize
  have h1 : 0 <= 1 + w := Int.add_nonneg (by decide : (0 : Int) <= 1) hw
  have h2 := Int.add_nonneg hq (Int.mul_nonneg he h1)
  have ha := Int.add_le_add_left h2 2
  rw [Int.add_zero] at ha
  rw [Int.add_assoc 2 q (e * (1 + w))]
  exact ha

theorem unarySize_ge_base_edges {q e w : Int} (he : 0 <= e) (hw : 1 <= w) :
    2 + q + 2 * e <= unarySize q e w := by
  unfold unarySize
  have h2w : 2 <= 1 + w := Int.add_le_add_left hw 1
  have hm := Int.mul_le_mul_of_nonneg_left h2w he
  rw [Int.mul_comm e 2] at hm
  exact Int.add_le_add_left hm (2 + q)

theorem unarySize_mono_w {q e w1 w2 : Int} (he : 0 <= e) (hw : w1 <= w2) :
    unarySize q e w1 <= unarySize q e w2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.add_le_add_left hw 1) he) (2 + q)

theorem unarySize_zero_edges (q w : Int) : unarySize q 0 w = 2 + q := by
  unfold unarySize
  rw [Int.zero_mul, Int.add_zero]

theorem compGuard_self_zero_eff (g : Int) : compGuard g g 0 = g := by
  unfold compGuard maxI
  rw [Int.sub_zero, dite_eq_left (Int.le_refl g)]

end VassGuardComposition
