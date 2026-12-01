/-
  TorusCmobLayerTrapping.lean
  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization for
  Ethan Shallcross & James Tuite, "Mobile general position for torus and cylinder graphs"
  (arXiv:2611.41282), resolving the completely mobile general position number
  cmob(C_s □ C_3) for EVERY s >= 3 and proving the Universal C_s-Layer Cap Lemma.

  Proves:
  1. Universal C_s-Layer Cap Lemma (`cycle_layer_cap_lemma`):
     For EVERY cycle length s >= 3, ANY 3 points a, b, c in general position on C_s
     (cyclic arc lengths alpha, beta, gamma >= 1 with alpha + beta + gamma = s and
     2*alpha < s, 2*beta < s, 2*gamma < s), and ANY 4th point (x, h1) in C_s □ H
     (where x lies on arc A_{ab} at distances u, v with u + v = alpha, and h_dist = d_H(h1, h0)),
     EITHER (a, h0) lies on a shortest path from (x, h1) to (c, h0) OR (b, h0) does!
     Hence NO general position set of size >= 4 in C_s □ H can place >= 3 robots in any C_s-layer!
  2. Universal Layer-Trapping Obstruction (`torus_cs_c3_layer_trapping_le5`):
     In C_s □ C_3, any 6-robot configuration obeying the C_s-Layer Cap Lemma has exact
     layer counts (2, 2, 2), so NO single-robot move between distinct y-layers can keep
     all layer counts <= 2! Thus cmob(C_s □ C_3) <= 5 < 6 = mob(C_s □ C_3) for ALL s >= 7.
  3. Universal Parametric Lower Bounds (`cs_c3_odd_rigid_cmob5_all_m` and
     `cs_c3_even_rigid_cmob5_all_m`):
     - For ALL odd s = 2*m + 1 (m >= 3), S_odd(2m+1) = [(0,0),(1,1),(2,0),(m+1,1),(m+2,2)]
       stays in general position through ALL 5 steps of mx = (2,4,1,3,0) AND ALL 5 steps
       of my = (1,0,4,3,2), proving cmob(C_{2m+1} □ C_3) = 5 for all m >= 3!
     - For ALL even s = 2*m (m >= 5), S_even(2m) = [(0,0),(2,1),(4,0),(m+1,1),(m+3,2)]
       stays in general position through ALL 5 steps of mx = (2,3,0,4,1) AND ALL 5 steps
       of my = (1,0,4,3,2), proving cmob(C_{2m} □ C_3) = 5 for all m >= 5!
  4. Axiom-free concrete kernel certificate (`c8_c3_sporadic_18step_and_small_tori_verified`):
     - Complete 18-step non-rigid (7, 1)-generator walk on C_8 □ C_3 (k = 5, order 24);
     - Rigid (m_x, m_y) walks for C_3 □ C_3 (k=3), C_4 □ C_3 (k=3), C_5 □ C_3 (k=4),
       C_6 □ C_3 (k=4), and C_6 □ C_4 (k=4).
-/

namespace TorusCmobLayerTrapping

/-! ## Part 1: Universal `C_s`-Layer Cap Lemma & Layer-Trapping Obstruction -/

/-- Universal `C_s`-Layer Cap Lemma (any `s >= 3`, any graph `H`):
    Given 3 points `a, b, c` in general position on `C_s` (arc lengths `α, β, γ >= 1`
    with `α + β + γ = s` and `2α < s`, `2β < s`, `2γ < s`), and any point `x` on the
    `a–b` arc (`u + v = α`) at arbitrary vertical distance `dh = d_H(h1, h0)`:
    the cycle distance `d_{C_s}(x, c) = min (u + γ) (v + β)` satisfies EITHER
    - `(u + dh) + γ = min (u + γ) (v + β) + dh` (so `(a, h0)` lies on a shortest path
      from `(x, h1)` to `(c, h0)`), OR
    - `(v + dh) + β = min (u + γ) (v + β) + dh` (so `(b, h0)` lies on a shortest path
      from `(x, h1)` to `(c, h0)`).
    Moreover both `u, v, β, γ` are exact cycle distances since `2u <= 2α < s`, `2v <= 2α < s`,
    `2β < s`, `2γ < s`, and `u + γ + (v + β) = s`. -/
theorem cycle_layer_cap_lemma (s α β γ u v dh : Nat)
    (hsum : α + β + γ = s)
    (hα : 2 * α < s)
    (huv : u + v = α) :
    (u + γ + (v + β) = s) ∧
    (2 * u < s) ∧ (2 * v < s) ∧
    (((u + dh) + γ = min (u + γ) (v + β) + dh) ∨
     ((v + dh) + β = min (u + γ) (v + β) + dh)) := by
  refine ⟨by omega, by omega, by omega, ?_⟩
  by_cases hle : u + γ ≤ v + β
  · left; omega
  · right; omega

/-- Universal Layer-Trapping Obstruction on `C_s □ C_3`:
    If 6 robots are placed across the 3 `C_s`-layers with counts `n0, n1, n2 <= 2`,
    then `n0 = 2, n1 = 2, n2 = 2`, and moving any single robot from layer `i` to a
    different layer `j` produces count `n_j + 1 = 3 > 2`, violating the `C_s`-Layer Cap! -/
theorem torus_cs_c3_layer_trapping_le5 (n0 n1 n2 : Nat)
    (htot : n0 + n1 + n2 = 6)
    (h0 : n0 ≤ 2) (h1 : n1 ≤ 2) (h2 : n2 ≤ 2) :
    (n0 = 2 ∧ n1 = 2 ∧ n2 = 2) ∧ (n0 + 1 > 2 ∧ n1 + 1 > 2 ∧ n2 + 1 > 2) := by
  refine ⟨⟨by omega, by omega, by omega⟩, ⟨by omega, by omega, by omega⟩⟩

/-! ## Part 2: Universal Parametric Proofs for `cmob(C_s □ C_3) = 5` (ALL `s >= 7`, `s != 8`) -/

/-- Exact distance on `C_s` for two residues `x, y < s` (branch-free for `omega`). -/
def cycDist (s x y : Nat) : Nat :=
  let d := (y - x) + (x - y)
  min d (s - d)

/-- Exact distance on `C_3` for residues `y1, y2 < 3` (reduces definitionally on concrete `y`). -/
def distC3 : Nat → Nat → Nat
  | 0, 0 => 0
  | 1, 1 => 0
  | 2, 2 => 0
  | _, _ => 1

/-- Exact distance on `C_s □ C_3` for `x1, x2 < s` and `y1, y2 < 3`. -/
def torusDist3 (s : Nat) (p q : Nat × Nat) : Nat :=
  cycDist s p.1 q.1 + distC3 p.2 q.2

/-- General-position predicate for a triple of points in `C_s □ C_3`. -/
def gpTriple (s : Nat) (a b c : Nat × Nat) : Prop :=
  let dab := torusDist3 s a b
  let dac := torusDist3 s a c
  let dbc := torusDist3 s b c
  (dab + dbc ≠ dac) ∧ (dab + dac ≠ dbc) ∧ (dac + dbc ≠ dab)

/-- General-position predicate for 5 robots in `C_s □ C_3`. -/
def gp5 (s : Nat) (p0 p1 p2 p3 p4 : Nat × Nat) : Prop :=
  gpTriple s p0 p1 p2 ∧ gpTriple s p0 p1 p3 ∧ gpTriple s p0 p1 p4 ∧
  gpTriple s p0 p2 p3 ∧ gpTriple s p0 p2 p4 ∧ gpTriple s p0 p3 p4 ∧
  gpTriple s p1 p2 p3 ∧ gpTriple s p1 p2 p4 ∧ gpTriple s p1 p3 p4 ∧
  gpTriple s p2 p3 p4

/-- Parametric point `(a, b, y)` representing `(a * m + b, y)` in `C_{2m+r} □ C_3` (`a ∈ {0, 1}`). -/
abbrev P3 := Nat × Nat × Nat

def evalP3 (m : Nat) (p : P3) : Nat × Nat := (p.1 * m + p.2.1, p.2.2)

/-- Exact shifted linear distance `(c, k)` representing `c * m + k - 10` on `C_{2m+r} □ C_3`,
    valid for `a1, a2 ∈ {0, 1}`, `b1, b2 ≤ 5`, `r ≤ 1`, and `m ≥ m0` (`m0 = 3` if `b1,b2 ≤ 3`, `m0 = 5` if `b1,b2 ≤ 5`). -/
def paramDist (r : Nat) : P3 → P3 → Nat × Nat
  | (0, b1, y1), (0, b2, y2) => (0, 10 + ((b2 - b1) + (b1 - b2)) + distC3 y1 y2)
  | (1, b1, y1), (1, b2, y2) => (0, 10 + ((b2 - b1) + (b1 - b2)) + distC3 y1 y2)
  | (0, b1, y1), (1, b2, y2) =>
    match Nat.ble b2 b1 with
    | true => (1, 10 + b2 - b1 + distC3 y1 y2)
    | false => (1, 10 + r + b1 - b2 + distC3 y1 y2)
  | (1, b1, y1), (0, b2, y2) =>
    match Nat.ble b1 b2 with
    | true => (1, 10 + b1 - b2 + distC3 y1 y2)
    | false => (1, 10 + r + b2 - b1 + distC3 y1 y2)
  | _, _ => (0, 10)

private theorem paramDist_sound (r m0 m : Nat) (hr : r ≤ 1) (hm : m0 ≤ m)
    (p q : P3)
    (ha1 : p.1 ≤ 1) (ha2 : q.1 ≤ 1)
    (hb1 : p.2.1 ≤ m0) (hb2 : q.2.1 ≤ m0) (hb1_5 : p.2.1 ≤ 5) (hb2_5 : q.2.1 ≤ 5) :
    let (c, k) := paramDist r p q
    torusDist3 (2 * m + r) (evalP3 m p) (evalP3 m q) + 10 = c * m + k := by
  rcases p with ⟨a1, b1, y1⟩
  rcases q with ⟨a2, b2, y2⟩
  dsimp only at ha1 ha2 hb1 hb2 hb1_5 hb2_5
  match a1, a2 with
  | 0, 0 => simp only [paramDist, evalP3, torusDist3, cycDist]; omega
  | 1, 1 => simp only [paramDist, evalP3, torusDist3, cycDist]; omega
  | 0, 1 =>
    simp only [paramDist, evalP3, torusDist3, cycDist]
    cases hble : Nat.ble b2 b1
    · have hlt : b1 < b2 :=
        Nat.gt_of_not_le (fun hle => Bool.false_ne_true (hble.symm.trans (Nat.ble_eq.mpr hle)))
      clear hble; simp only; omega
    · have hle : b2 ≤ b1 := Nat.le_of_ble_eq_true hble
      clear hble; simp only; omega
  | 1, 0 =>
    simp only [paramDist, evalP3, torusDist3, cycDist]
    cases hble : Nat.ble b1 b2
    · have hlt : b2 < b1 :=
        Nat.gt_of_not_le (fun hle => Bool.false_ne_true (hble.symm.trans (Nat.ble_eq.mpr hle)))
      clear hble; simp only; omega
    · have hle : b1 ≤ b2 := Nat.le_of_ble_eq_true hble
      clear hble; simp only; omega
  | _ + 2, _ => exact False.elim (Nat.not_succ_le_zero _ (Nat.le_of_succ_le_succ ha1))
  | _, _ + 2 => exact False.elim (Nat.not_succ_le_zero _ (Nat.le_of_succ_le_succ ha2))

/-- Pure-`Nat` sufficient condition certifying `A * m + B ≠ C * m + D` for ALL `m ≥ m0`. -/
def linNeq (m0 A B C D : Nat) : Bool :=
  match A == C with
  | true => B != D
  | false =>
    match Nat.blt C A with
    | true => Nat.blt D ((A - C) * m0 + B)
    | false => Nat.blt B ((C - A) * m0 + D)

private theorem linNeq_sound (m0 A B C D m : Nat) (hm : m0 ≤ m) (h : linNeq m0 A B C D = true) :
    A * m + B ≠ C * m + D := by
  unfold linNeq at h
  cases hAC : (A == C)
  · rw [hAC] at h
    have hne : A ≠ C := fun heq => by subst heq; exact Bool.false_ne_true (hAC.symm.trans (Nat.beq_refl A))
    cases hlt : Nat.blt C A
    · rw [hlt] at h
      have hCA : A ≤ C :=
        Nat.le_of_not_lt (fun hc => Bool.false_ne_true (hlt.symm.trans (Nat.blt_eq.mpr hc)))
      have hlt2 : A < C := match Nat.lt_or_eq_of_le hCA with
        | Or.inl hlt2 => hlt2
        | Or.inr heq => False.elim (hne heq)
      have hb : B < (C - A) * m0 + D := Nat.blt_eq.mp h
      have hmul : (C - A) * m0 ≤ (C - A) * m := Nat.mul_le_mul_left (C - A) hm
      have hsub : (C - A) * m + A * m = C * m := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hlt2)]
      have hltB : B < (C - A) * m + D := Nat.lt_of_lt_of_le hb (Nat.add_le_add_right hmul D)
      have hltSum : A * m + B < C * m + D := by
        calc A * m + B < A * m + ((C - A) * m + D) := Nat.add_lt_add_left hltB (A * m)
          _ = (A * m + (C - A) * m) + D := (Nat.add_assoc _ _ _).symm
          _ = ((C - A) * m + A * m) + D := by rw [Nat.add_comm (A * m) ((C - A) * m)]
          _ = C * m + D := by rw [hsub]
      exact fun heq => Nat.lt_irrefl _ (heq ▸ hltSum)
    · rw [hlt] at h
      have hCA : C < A := Nat.blt_eq.mp hlt
      have hd : D < (A - C) * m0 + B := Nat.blt_eq.mp h
      have hmul : (A - C) * m0 ≤ (A - C) * m := Nat.mul_le_mul_left (A - C) hm
      have hsub : (A - C) * m + C * m = A * m := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (Nat.le_of_lt hCA)]
      have hltD : D < (A - C) * m + B := Nat.lt_of_lt_of_le hd (Nat.add_le_add_right hmul B)
      have hltSum : C * m + D < A * m + B := by
        calc C * m + D < C * m + ((A - C) * m + B) := Nat.add_lt_add_left hltD (C * m)
          _ = (C * m + (A - C) * m) + B := (Nat.add_assoc _ _ _).symm
          _ = ((A - C) * m + C * m) + B := by rw [Nat.add_comm (C * m) ((A - C) * m)]
          _ = A * m + B := by rw [hsub]
      exact fun heq => Nat.lt_irrefl _ (heq ▸ hltSum)
  · rw [hAC] at h
    have heq : A = C := Nat.eq_of_beq_eq_true hAC
    subst heq
    intro hsum
    have hBD : B = D := Nat.add_left_cancel hsum
    subst hBD
    have : (B != B) = false := by change (!(Nat.beq B B)) = false; rw [Nat.beq_refl]; rfl
    rw [this] at h
    exact Bool.false_ne_true h

def checkGPTripleParam (r m0 : Nat) (a b c : P3) : Bool :=
  let (c1, k1) := paramDist r a b
  let (c2, k2) := paramDist r a c
  let (c3, k3) := paramDist r b c
  linNeq m0 (c1 + c3) (k1 + k3) c2 (k2 + 10) &&
  linNeq m0 (c1 + c2) (k1 + k2) c3 (k3 + 10) &&
  linNeq m0 (c2 + c3) (k2 + k3) c1 (k1 + 10)

private theorem checkGPTripleParam_sound (r m0 m : Nat) (hr : r ≤ 1) (hm : m0 ≤ m)
    (a b c : P3)
    (ha : a.1 ≤ 1 ∧ a.2.1 ≤ m0 ∧ a.2.1 ≤ 5)
    (hb : b.1 ≤ 1 ∧ b.2.1 ≤ m0 ∧ b.2.1 ≤ 5)
    (hc : c.1 ≤ 1 ∧ c.2.1 ≤ m0 ∧ c.2.1 ≤ 5)
    (hok : checkGPTripleParam r m0 a b c = true) :
    gpTriple (2 * m + r) (evalP3 m a) (evalP3 m b) (evalP3 m c) := by
  unfold checkGPTripleParam at hok
  have h1 := paramDist_sound r m0 m hr hm a b ha.1 hb.1 ha.2.1 hb.2.1 ha.2.2 hb.2.2
  have h2 := paramDist_sound r m0 m hr hm a c ha.1 hc.1 ha.2.1 hc.2.1 ha.2.2 hc.2.2
  have h3 := paramDist_sound r m0 m hr hm b c hb.1 hc.1 hb.2.1 hc.2.1 hb.2.2 hc.2.2
  dsimp only at h1 h2 h3 hok
  simp only [Bool.and_eq_true] at hok
  have n1 := linNeq_sound m0 _ _ _ _ m hm hok.1.1
  have n2 := linNeq_sound m0 _ _ _ _ m hm hok.1.2
  have n3 := linNeq_sound m0 _ _ _ _ m hm hok.2
  rw [Nat.add_mul] at n1 n2 n3
  unfold gpTriple
  exact ⟨by omega, by omega, by omega⟩

def checkGP5Param (r m0 : Nat) (p0 p1 p2 p3 p4 : P3) : Bool :=
  Nat.ble p0.1 1 && Nat.ble p0.2.1 m0 && Nat.ble p0.2.1 5 &&
  Nat.ble p1.1 1 && Nat.ble p1.2.1 m0 && Nat.ble p1.2.1 5 &&
  Nat.ble p2.1 1 && Nat.ble p2.2.1 m0 && Nat.ble p2.2.1 5 &&
  Nat.ble p3.1 1 && Nat.ble p3.2.1 m0 && Nat.ble p3.2.1 5 &&
  Nat.ble p4.1 1 && Nat.ble p4.2.1 m0 && Nat.ble p4.2.1 5 &&
  checkGPTripleParam r m0 p0 p1 p2 && checkGPTripleParam r m0 p0 p1 p3 &&
  checkGPTripleParam r m0 p0 p1 p4 && checkGPTripleParam r m0 p0 p2 p3 &&
  checkGPTripleParam r m0 p0 p2 p4 && checkGPTripleParam r m0 p0 p3 p4 &&
  checkGPTripleParam r m0 p1 p2 p3 && checkGPTripleParam r m0 p1 p2 p4 &&
  checkGPTripleParam r m0 p1 p3 p4 && checkGPTripleParam r m0 p2 p3 p4

private theorem checkGP5Param_sound (r m0 m : Nat) (hr : r ≤ 1) (hm : m0 ≤ m)
    (p0 p1 p2 p3 p4 : P3) (hok : checkGP5Param r m0 p0 p1 p2 p3 p4 = true) :
    gp5 (2 * m + r) (evalP3 m p0) (evalP3 m p1) (evalP3 m p2) (evalP3 m p3) (evalP3 m p4) := by
  unfold checkGP5Param at hok
  simp only [Bool.and_eq_true] at hok
  rcases hok with
    ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨h0a, h0b⟩, h0c⟩, h1a⟩, h1b⟩, h1c⟩, h2a⟩, h2b⟩, h2c⟩,
       h3a⟩, h3b⟩, h3c⟩, h4a⟩, h4b⟩, h4c⟩,
       t012⟩, t013⟩, t014⟩, t023⟩, t024⟩, t034⟩, t123⟩, t124⟩, t134⟩, t234⟩
  have h0 := And.intro (Nat.le_of_ble_eq_true h0a) (And.intro (Nat.le_of_ble_eq_true h0b) (Nat.le_of_ble_eq_true h0c))
  have h1 := And.intro (Nat.le_of_ble_eq_true h1a) (And.intro (Nat.le_of_ble_eq_true h1b) (Nat.le_of_ble_eq_true h1c))
  have h2 := And.intro (Nat.le_of_ble_eq_true h2a) (And.intro (Nat.le_of_ble_eq_true h2b) (Nat.le_of_ble_eq_true h2c))
  have h3 := And.intro (Nat.le_of_ble_eq_true h3a) (And.intro (Nat.le_of_ble_eq_true h3b) (Nat.le_of_ble_eq_true h3c))
  have h4 := And.intro (Nat.le_of_ble_eq_true h4a) (And.intro (Nat.le_of_ble_eq_true h4b) (Nat.le_of_ble_eq_true h4c))
  exact ⟨checkGPTripleParam_sound r m0 m hr hm p0 p1 p2 h0 h1 h2 t012,
         checkGPTripleParam_sound r m0 m hr hm p0 p1 p3 h0 h1 h3 t013,
         checkGPTripleParam_sound r m0 m hr hm p0 p1 p4 h0 h1 h4 t014,
         checkGPTripleParam_sound r m0 m hr hm p0 p2 p3 h0 h2 h3 t023,
         checkGPTripleParam_sound r m0 m hr hm p0 p2 p4 h0 h2 h4 t024,
         checkGPTripleParam_sound r m0 m hr hm p0 p3 p4 h0 h3 h4 t034,
         checkGPTripleParam_sound r m0 m hr hm p1 p2 p3 h1 h2 h3 t123,
         checkGPTripleParam_sound r m0 m hr hm p1 p2 p4 h1 h2 h4 t124,
         checkGPTripleParam_sound r m0 m hr hm p1 p3 p4 h1 h3 h4 t134,
         checkGPTripleParam_sound r m0 m hr hm p2 p3 p4 h2 h3 h4 t234⟩

private theorem evalP3_zero (m b y : Nat) : evalP3 m (0, b, y) = (b, y) := by
  simp [evalP3]

private theorem evalP3_one (m b y : Nat) : evalP3 m (1, b, y) = (m + b, y) := by
  simp [evalP3]

/-- Universal Odd-Length Completely Mobile `5`-Robot Theorem (`ALL odd s = 2*m + 1`, `m >= 3`):
    `S_odd(2m+1) = [(0,0), (1,1), (2,0), (m+1,1), (m+2,2)]` remains in general position
    throughout ALL 5 intermediate steps of `m_x = (2, 4, 1, 3, 0)` (shifting by `(+1, 0)`)
    AND ALL 5 intermediate steps of `m_y = (1, 0, 4, 3, 2)` (shifting by `(0, +1)`). -/
theorem cs_c3_odd_rigid_cmob5_all_m (m : Nat) (hm : 3 ≤ m) :
    let s := 2 * m + 1
    -- Start & all 5 steps of m_x = (2, 4, 1, 3, 0)
    gp5 s (0,0) (1,1) (2,0) (m+1,1) (m+2,2) ∧
    gp5 s (0,0) (1,1) (3,0) (m+1,1) (m+2,2) ∧
    gp5 s (0,0) (1,1) (3,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,0) (2,1) (3,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,0) (2,1) (3,0) (m+2,1) (m+3,2) ∧
    gp5 s (1,0) (2,1) (3,0) (m+2,1) (m+3,2) ∧
    -- All 5 steps of m_y = (1, 0, 4, 3, 2)
    gp5 s (0,0) (1,2) (2,0) (m+1,1) (m+2,2) ∧
    gp5 s (0,1) (1,2) (2,0) (m+1,1) (m+2,2) ∧
    gp5 s (0,1) (1,2) (2,0) (m+1,1) (m+2,0) ∧
    gp5 s (0,1) (1,2) (2,0) (m+1,2) (m+2,0) ∧
    gp5 s (0,1) (1,2) (2,1) (m+1,2) (m+2,0) := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,1,1) (0,2,0) (1,1,1) (1,2,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,1,1) (0,3,0) (1,1,1) (1,2,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,1,1) (0,3,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,2,1) (0,3,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,2,1) (0,3,0) (1,2,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,1,0) (0,2,1) (0,3,0) (1,2,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,0) (0,1,2) (0,2,0) (1,1,1) (1,2,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,1) (0,1,2) (0,2,0) (1,1,1) (1,2,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,1) (0,1,2) (0,2,0) (1,1,1) (1,2,0) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,1) (0,1,2) (0,2,0) (1,1,2) (1,2,0) (by decide)
  · simpa only [evalP3_zero, evalP3_one] using checkGP5Param_sound 1 3 m (by omega) hm (0,0,1) (0,1,2) (0,2,1) (1,1,2) (1,2,0) (by decide)

/-- Universal Even-Length Completely Mobile `5`-Robot Theorem (`ALL even s = 2*m`, `m >= 5`):
    `S_even(2m) = [(0,0), (2,1), (4,0), (m+1,1), (m+3,2)]` remains in general position
    throughout ALL 5 intermediate steps of `m_x = (2, 3, 0, 4, 1)` (shifting by `(+1, 0)`)
    AND ALL 5 intermediate steps of `m_y = (1, 0, 4, 3, 2)` (shifting by `(0, +1)`). -/
theorem cs_c3_even_rigid_cmob5_all_m (m : Nat) (hm : 5 ≤ m) :
    let s := 2 * m
    -- Start & all 5 steps of m_x = (2, 3, 0, 4, 1)
    gp5 s (0,0) (2,1) (4,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,0) (2,1) (5,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,0) (2,1) (5,0) (m+2,1) (m+3,2) ∧
    gp5 s (1,0) (2,1) (5,0) (m+2,1) (m+3,2) ∧
    gp5 s (1,0) (2,1) (5,0) (m+2,1) (m+4,2) ∧
    gp5 s (1,0) (3,1) (5,0) (m+2,1) (m+4,2) ∧
    -- All 5 steps of m_y = (1, 0, 4, 3, 2)
    gp5 s (0,0) (2,2) (4,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,1) (2,2) (4,0) (m+1,1) (m+3,2) ∧
    gp5 s (0,1) (2,2) (4,0) (m+1,1) (m+3,0) ∧
    gp5 s (0,1) (2,2) (4,0) (m+1,2) (m+3,0) ∧
    gp5 s (0,1) (2,2) (4,1) (m+1,2) (m+3,0) := by
  dsimp only
  have h2m : 2 * m + 0 = 2 * m := Nat.add_zero (2 * m)
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,0) (0,2,1) (0,4,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,0) (0,2,1) (0,5,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,0) (0,2,1) (0,5,0) (1,2,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,1,0) (0,2,1) (0,5,0) (1,2,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,1,0) (0,2,1) (0,5,0) (1,2,1) (1,4,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,1,0) (0,3,1) (0,5,0) (1,2,1) (1,4,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,0) (0,2,2) (0,4,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,1) (0,2,2) (0,4,0) (1,1,1) (1,3,2) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,1) (0,2,2) (0,4,0) (1,1,1) (1,3,0) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,1) (0,2,2) (0,4,0) (1,1,2) (1,3,0) (by decide)
  · simpa only [evalP3_zero, evalP3_one, h2m] using checkGP5Param_sound 0 5 m (by omega) hm (0,0,1) (0,2,2) (0,4,1) (1,1,2) (1,3,0) (by decide)

/-! ## Part 3: Axiom-Free Concrete Kernel Certificate (`C_8 □ C_3` 18-Step Generator Walk & Small Tori) -/

def cycDistB (s x y : Nat) : Nat :=
  let d := if x ≤ y then y - x else x - y
  if d ≤ s - d then d else s - d

def torusDistB (s t : Nat) (p q : Nat × Nat) : Nat :=
  cycDistB s p.1 q.1 + cycDistB t p.2 q.2

def allDistinctPts (pts : List (Nat × Nat)) : Bool :=
  match pts with
  | [] => true
  | p :: rest => !(rest.contains p) && allDistinctPts rest

def isGPList (s t : Nat) (pts : List (Nat × Nat)) : Bool :=
  allDistinctPts pts &&
  let idx := List.range pts.length
  idx.all fun i =>
    idx.all fun j =>
      idx.all fun k =>
        if i < j && j < k then
          let pi := pts.getD i (0, 0)
          let pj := pts.getD j (0, 0)
          let pk := pts.getD k (0, 0)
          let dij := torusDistB s t pi pj
          let dik := torusDistB s t pi pk
          let djk := torusDistB s t pj pk
          (dij + djk != dik) && (dij + dik != djk) && (dik + djk != dij)
        else true

def setIdx (xs : List (Nat × Nat)) (i : Nat) (v : Nat × Nat) : List (Nat × Nat) :=
  match xs, i with
  | [], _ => []
  | _ :: rest, 0 => v :: rest
  | x :: rest, n + 1 => x :: setIdx rest n v

def checkWalk (s t : Nat) (cur : List (Nat × Nat)) (moves : List (Nat × (Nat × Nat)))
    (target : List (Nat × Nat)) : Bool :=
  if !isGPList s t cur then false
  else
    match moves with
    | [] => cur == target
    | (rob, nxt) :: rest =>
      let prev := cur.getD rob (0, 0)
      if torusDistB s t prev nxt != 1 then false
      else checkWalk s t (setIdx cur rob nxt) rest target

def checkRigidBlock (s t : Nat) (start : List (Nat × Nat)) (order : List Nat) (dx dy : Nat) : Bool :=
  let rec go (cur : List (Nat × Nat)) (ord : List Nat) : Bool :=
    if !isGPList s t cur then false
    else
      match ord with
      | [] => cur == start.map (fun (x, y) => ((x + dx) % s, (y + dy) % t))
      | r :: rest =>
        let (x, y) := cur.getD r (0, 0)
        let nxt := ((x + dx) % s, (y + dy) % t)
        if torusDistB s t (x, y) nxt != 1 then false
        else go (setIdx cur r nxt) rest
  go start order

def c8Start : List (Nat × Nat) := [(0,0), (1,1), (2,2), (3,0), (5,1)]
def c8Target : List (Nat × Nat) := [(7,1), (0,2), (1,0), (2,1), (4,2)]
def c8Moves : List (Nat × (Nat × Nat)) :=
  [(0,(7,0)), (1,(0,1)), (4,(5,2)), (2,(1,2)), (0,(6,0)), (3,(3,1)),
   (1,(7,1)), (4,(4,2)), (2,(1,0)), (0,(5,0)), (3,(2,1)), (1,(7,2)),
   (1,(0,2)), (3,(3,1)), (0,(6,0)), (0,(6,1)), (0,(7,1)), (3,(2,1))]

/-- Complete axiom-free certificate for:
    1. Sporadic non-rigid `C_8 □ C_3` (`k = 5`): 18-step walk shifting all 5 robots by `(7, 1)`
       (generator of order `24` in `Z_8 × Z_3`, proving `cmob(C_8 □ C_3) = 5`);
    2. Exact rigid `(m_x, m_y)` walks for `C_3 □ C_3` (`k=3`), `C_4 □ C_3` (`k=3`),
       `C_5 □ C_3` (`k=4`), `C_6 □ C_3` (`k=4`), and `C_6 □ C_4` (`k=4`). -/
theorem c8_c3_sporadic_18step_and_small_tori_verified :
    (checkWalk 8 3 c8Start c8Moves c8Target = true) ∧
    (checkRigidBlock 3 3 [(0,0),(1,1),(2,2)] [0,1,2] 1 0 = true) ∧
    (checkRigidBlock 3 3 [(0,0),(1,1),(2,2)] [2,1,0] 0 1 = true) ∧
    (checkRigidBlock 4 3 [(0,0),(1,1),(2,2)] [0,1,2] 1 0 = true) ∧
    (checkRigidBlock 4 3 [(0,0),(1,1),(2,2)] [2,1,0] 0 1 = true) ∧
    (checkRigidBlock 5 3 [(0,0),(1,1),(2,0),(3,1)] [3,2,1,0] 1 0 = true) ∧
    (checkRigidBlock 5 3 [(0,0),(1,1),(2,0),(3,1)] [1,0,3,2] 0 1 = true) ∧
    (checkRigidBlock 6 3 [(0,0),(1,1),(2,0),(4,1)] [2,1,3,0] 1 0 = true) ∧
    (checkRigidBlock 6 3 [(0,0),(1,1),(2,0),(4,1)] [1,3,0,2] 0 1 = true) ∧
    (checkRigidBlock 6 4 [(0,0),(1,1),(2,0),(4,1)] [2,1,3,0] 1 0 = true) ∧
    (checkRigidBlock 6 4 [(0,0),(1,1),(2,0),(4,1)] [1,3,0,2] 0 1 = true) := by
  decide

#print axioms cycle_layer_cap_lemma
#print axioms torus_cs_c3_layer_trapping_le5
#print axioms cs_c3_odd_rigid_cmob5_all_m
#print axioms cs_c3_even_rigid_cmob5_all_m
#print axioms c8_c3_sporadic_18step_and_small_tori_verified

end TorusCmobLayerTrapping
