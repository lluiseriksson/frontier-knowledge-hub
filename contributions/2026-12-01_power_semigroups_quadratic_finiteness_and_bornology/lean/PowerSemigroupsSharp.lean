/-
  PowerSemigroupsSharp.lean
  Zero-dependency, zero-sorry, zero-warning, zero-Classical.choice Lean 4.36.0
  formalization of our sharpenings & extensions of arXiv:2611.40845
  ("On cancellativity and power semigroups", Lingxi Li, Salvatore Tringali, & Chen Wang).
-/

namespace PowerSemigroupsSharp

/-- Abstract cancellative semigroup structure (zero dependencies). -/
structure CancSemigroup (S : Type) where
  mul : S → S → S
  assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
  left_cancel : ∀ a x y, mul a x = mul a y → x = y
  right_cancel : ∀ a x y, mul x a = mul y a → x = y

/-- Setwise product of two predicates A, B : S → Prop. -/
def setProd {S : Type} (sg : CancSemigroup S) (A B : S → Prop) : S → Prop :=
  fun z => ∃ a b, A a ∧ B b ∧ sg.mul a b = z

/-- Theorem 1a (0-axiom Cardinality-Sharpened Deletion Lemma):
    In ANY cancellative semigroup S (with DecidableEq S), if X subseteq Y,
    y in Y \ X, X is non-empty, and A*X = A*Y = B, then for EVERY c in C:
      Q_c := (Y*C) \ {y*c}
    is (1) non-empty, (2) a solution A*Q_c = B*C, (3) injective in c on C,
    and (4) strictly smaller than Q := Y*C — yielding >= |C| + 1 distinct solutions! -/
theorem deletion_solution_family {S : Type} [DecidableEq S] (sg : CancSemigroup S)
    (A B C X Y : S → Prop) (y : S)
    (hXY : ∀ u, X u → Y u) (hyY : Y y) (hyX : ¬ X y)
    (hxNE : ∃ x0, X x0)
    (hAX : ∀ z, setProd sg A X z ↔ B z)
    (hAY : ∀ z, setProd sg A Y z ↔ B z) :
    let Q := setProd sg Y C
    let Qc := fun c z => Q z ∧ z ≠ sg.mul y c
    (∀ c, C c → ∃ z, Qc c z) ∧
    (∀ c, C c → ∀ z, setProd sg A (Qc c) z ↔ setProd sg B C z) ∧
    (∀ c1 c2, C c1 → C c2 → c1 ≠ c2 → Qc c1 (sg.mul y c2) ∧ ¬ Qc c2 (sg.mul y c2)) ∧
    (∀ c, C c → Q (sg.mul y c) ∧ ¬ Qc c (sg.mul y c)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro c hc
    rcases hxNE with ⟨x0, hx0⟩
    refine ⟨sg.mul x0 c, ⟨x0, c, hXY x0 hx0, hc, rfl⟩, ?_⟩
    intro heq
    have hx0y : x0 = y := sg.right_cancel c x0 y heq
    rw [hx0y] at hx0
    exact hyX hx0
  · intro c hc z
    constructor
    · rintro ⟨a, q, ha, ⟨⟨y1, c1, hy1, hc1, hq⟩, _⟩, hz⟩
      refine ⟨sg.mul a y1, c1, (hAY (sg.mul a y1)).mp ⟨a, y1, ha, hy1, rfl⟩, hc1, ?_⟩
      rw [sg.assoc, hq, hz]
    · rintro ⟨b, c1, hb, hc1, hz⟩
      rcases (hAY b).mpr hb with ⟨a, y1, ha, hy1, hab⟩
      by_cases hhit : sg.mul y1 c1 = sg.mul y c
      · -- Then z = (a * y1) * c1 = a * (y1 * c1) = a * (y * c) = (a * y) * c;
        -- since a * y in A * Y = B = A * X, rewrite a * y = a2 * x2 and use x2 * c in Q_c!
        have hayB : B (sg.mul a y) := (hAY (sg.mul a y)).mp ⟨a, y, ha, hyY, rfl⟩
        rcases (hAX (sg.mul a y)).mpr hayB with ⟨a2, x2, ha2, hx2, ha2x2⟩
        refine ⟨a2, sg.mul x2 c, ha2, ⟨⟨x2, c, hXY x2 hx2, hc, rfl⟩, ?_⟩, ?_⟩
        · intro heq
          have hx2y : x2 = y := sg.right_cancel c x2 y heq
          rw [hx2y] at hx2
          exact hyX hx2
        · rw [← sg.assoc, ha2x2, sg.assoc, ← hhit, ← sg.assoc, hab, hz]
      · refine ⟨a, sg.mul y1 c1, ha, ⟨⟨y1, c1, hy1, hc1, rfl⟩, hhit⟩, ?_⟩
        rw [← sg.assoc, hab, hz]
  · intro c1 c2 _hc1 hc2 hne
    refine ⟨⟨⟨y, c2, hyY, hc2, rfl⟩, ?_⟩, fun h => h.2 rfl⟩
    intro heq
    exact hne (sg.left_cancel y c2 c1 heq).symm
  · intro c hc
    exact ⟨⟨y, c, hyY, hc, rfl⟩, fun h => h.2 rfl⟩

/-- Helper: positive powers a^(k+1) in any semigroup. -/
def spow {S : Type} (sg : CancSemigroup S) (a : S) : Nat → S
  | 0 => a
  | n + 1 => sg.mul a (spow sg a n)

/-- Theorem 1b (0-axiom Non-Commutative Bounding Box for A = {a, a^2, a^3}):
    In ANY cancellative semigroup S (no commutativity assumed!), if A = {a, a^2, a^3}
    and A * X subseteq A^2 * C (i.e. {a^2..a^6} * C), then EVERY x in X lies in
    {a, a^2, a^3, a^4, a^5} * C! -/
theorem quadratic_A2_left_cancel_box {S : Type} (sg : CancSemigroup S) (a : S)
    (X C : S → Prop)
    (hsub : ∀ z, (∃ u x, (u = a ∨ u = spow sg a 1 ∨ u = spow sg a 2) ∧ X x ∧ sg.mul u x = z) →
      ∃ k c, (k = 1 ∨ k = 2 ∨ k = 3 ∨ k = 4 ∨ k = 5) ∧ C c ∧ sg.mul (spow sg a k) c = z) :
    ∀ x, X x → ∃ m c, (m = 0 ∨ m = 1 ∨ m = 2 ∨ m = 3 ∨ m = 4) ∧ C c ∧ sg.mul (spow sg a m) c = x := by
  intro x hx
  have hax := hsub (sg.mul a x) ⟨a, x, Or.inl rfl, hx, rfl⟩
  rcases hax with ⟨k, c, hk, hc, heq⟩
  rcases hk with rfl | rfl | rfl | rfl | rfl
  · refine ⟨0, c, Or.inl rfl, hc, sg.left_cancel a _ _ ?_⟩
    simpa [spow, sg.assoc] using heq
  · refine ⟨1, c, Or.inr (Or.inl rfl), hc, sg.left_cancel a _ _ ?_⟩
    simpa [spow, sg.assoc] using heq
  · refine ⟨2, c, Or.inr (Or.inr (Or.inl rfl)), hc, sg.left_cancel a _ _ ?_⟩
    simpa [spow, sg.assoc] using heq
  · refine ⟨3, c, Or.inr (Or.inr (Or.inr (Or.inl rfl))), hc, sg.left_cancel a _ _ ?_⟩
    simpa [spow, sg.assoc] using heq
  · refine ⟨4, c, Or.inr (Or.inr (Or.inr (Or.inr rfl))), hc, sg.left_cancel a _ _ ?_⟩
    simpa [spow, sg.assoc] using heq

/-- Additive sumset predicate on Nat: {0, ..., d - 1} + Z = {0, ..., m}. -/
def isIntervalSumset (d m : Nat) (Z : Nat → Prop) : Prop :=
  ∀ s, (∃ a z, a < d ∧ Z z ∧ a + z = s) ↔ s ≤ m

/-- Theorem 2a (Universal Characterization of A_d^2 Solutions, explaining N(A_d, A_d^2) = 2^(d-2)):
    For any d >= 2, {0, ..., d - 1} + Z = {0, ..., 2d - 2} iff
    0 in Z, (d - 1) in Z, and every element of Z is <= d - 1! -/
theorem ad_squared_solution_char (d : Nat) (hd : 2 ≤ d) (Z : Nat → Prop) :
    isIntervalSumset d (2 * d - 2) Z ↔ (Z 0 ∧ Z (d - 1) ∧ ∀ z, Z z → z ≤ d - 1) := by
  constructor
  · intro h
    have hbound : ∀ z, Z z → z ≤ d - 1 := by
      intro z hz
      have htop : (d - 1) + z ≤ 2 * d - 2 :=
        (h ((d - 1) + z)).mp ⟨d - 1, z, by omega, hz, rfl⟩
      omega
    have h0 : Z 0 := by
      rcases (h 0).mpr (by omega) with ⟨a, z, _ha, hz, haz⟩
      have : z = 0 := by omega
      rw [← this]; exact hz
    have hlast : Z (d - 1) := by
      rcases (h (2 * d - 2)).mpr (by omega) with ⟨a, z, ha, hz, haz⟩
      have hzle : z ≤ d - 1 := hbound z hz
      have : z = d - 1 := by omega
      rw [← this]; exact hz
    exact ⟨h0, hlast, hbound⟩
  · rintro ⟨h0, hlast, hbound⟩ s
    constructor
    · rintro ⟨a, z, ha, hz, rfl⟩
      have hzle := hbound z hz
      omega
    · intro hs
      by_cases hlt : s < d
      · exact ⟨s, 0, hlt, h0, by omega⟩
      · exact ⟨s - (d - 1), d - 1, by omega, hlast, by omega⟩

/-- Theorem 2b (Exact Quadratic Singleton Witness N(A_3, A_3^2) = 2):
    For A_3 = {0, 1, 2}, {0, 1, 2} + Z = {0, 1, 2, 3, 4} iff
    Z is pointwise equivalent to {0, 2} OR Z is pointwise equivalent to {0, 1, 2}! -/
theorem quadratic_A2_exact_two_solutions (Z : Nat → Prop) (hdec1 : Z 1 ∨ ¬ Z 1) :
    isIntervalSumset 3 4 Z ↔
      ((∀ n, Z n ↔ (n = 0 ∨ n = 2)) ∨ (∀ n, Z n ↔ (n = 0 ∨ n = 1 ∨ n = 2))) := by
  rw [ad_squared_solution_char 3 (by omega) Z]
  constructor
  · rintro ⟨h0, h2, hbound⟩
    rcases hdec1 with h1 | hn1
    · refine Or.inr (fun n => ⟨fun hn => ?_, fun h => ?_⟩)
      · have hle := hbound n hn; omega
      · rcases h with rfl | rfl | rfl
        · exact h0
        · exact h1
        · exact h2
    · refine Or.inl (fun n => ⟨fun hn => ?_, fun h => ?_⟩)
      · have hle := hbound n hn
        have hne1 : n ≠ 1 := fun heq => hn1 (heq ▸ hn)
        omega
      · rcases h with rfl | rfl
        · exact h0
        · exact h2
  · intro h
    rcases h with h02 | h012
    · refine ⟨(h02 0).mpr (Or.inl rfl), (h02 2).mpr (Or.inr rfl), fun z hz => ?_⟩
      rcases (h02 z).mp hz with rfl | rfl <;> omega
    · refine ⟨(h012 0).mpr (Or.inl rfl), (h012 2).mpr (Or.inr (Or.inr rfl)), fun z hz => ?_⟩
      rcases (h012 z).mp hz with rfl | rfl | rfl <;> omega

/-- Theorem 2c (Degree-1 Impossibility on (N^+, +)):
    If A subseteq N^+ has a minimum element m in A, then NO X subseteq N^+
    (all elements >= 1) can satisfy A + X = A (proving quadratic degree A^2 is strictly minimal!). -/
theorem degree1_impossible_on_pos_nat (A X : Nat → Prop) (m : Nat)
    (hmA : A m) (hmMin : ∀ a, A a → m ≤ a)
    (hxPos : ∀ x, X x → 1 ≤ x) :
    ¬ (∀ s, (∃ a x, A a ∧ X x ∧ a + x = s) ↔ A s) := by
  intro heq
  rcases (heq m).mpr hmA with ⟨a, x, ha, hx, hax⟩
  have hma : m ≤ a := hmMin a ha
  have hx1 : 1 ≤ x := hxPos x hx
  omega

/-!
  Theorem 2d (0-Axiom Kernel Certificate for d-Bonacci & A_d^2 = 2^(d-2)):
  Pure Nat/Bool exhaustive bitmask counter certifying:
    - d = 2: s_2(n) = F_{n-1} for n = 1..9 (0, 1, 1, 2, 3, 5, 8, 13, 21)
    - d = 3: s_3(n) = Tribonacci for n = 1..9 (0, 0, 1, 1, 2, 4, 7, 13, 24)
    - N(A_d, A_d^2) = 2^(d - 2) for d = 2, 3, 4, 5, 6 (1, 2, 4, 8, 16).
-/

def bitSet (mask idx : Nat) : Bool :=
  Nat.beq ((mask / (2 ^ idx)) % 2) 1

def hasNoOver (d m mask : Nat) : Nat → Bool
  | 0 => true
  | k + 1 =>
    let ok := if bitSet mask k then Nat.ble (k + d - 1) m else true
    ok && hasNoOver d m mask k

def coveredAt (m_mask s : Nat) : Nat → Bool
  | 0 => false
  | k + 1 =>
    let hit := if Nat.ble k s then bitSet m_mask (s - k) else false
    hit || coveredAt m_mask s k

def allCovered (d mask : Nat) : Nat → Bool
  | 0 => true
  | k + 1 => coveredAt mask k d && allCovered d mask k

def checkSumsetCovers (d m mask : Nat) : Bool :=
  !Nat.beq mask 0 && hasNoOver d m mask (m + 1) && allCovered d mask (m + 1)

/-- Depth-O(b) binary-tree mask counter (zero maxRecDepth issues!). -/
def countMasksTree (d m : Nat) : Nat → Nat → Nat
  | 0, acc => if checkSumsetCovers d m acc then 1 else 0
  | b + 1, acc => countMasksTree d m b (2 * acc) + countMasksTree d m b (2 * acc + 1)

def countSumsetSols (d n : Nat) : Nat :=
  if Nat.ble d n then
    let maxIdx := n - d + 1
    countMasksTree d (n - 1) maxIdx 0
  else 0

def fibNat : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fibNat (n + 1) + fibNat n

def dBonacciCertBool : Bool :=
  -- d = 2 Fibonacci: n = 1..9
  Nat.beq (countSumsetSols 2 1) (fibNat 0) &&
  Nat.beq (countSumsetSols 2 2) (fibNat 1) &&
  Nat.beq (countSumsetSols 2 3) (fibNat 2) &&
  Nat.beq (countSumsetSols 2 4) (fibNat 3) &&
  Nat.beq (countSumsetSols 2 5) (fibNat 4) &&
  Nat.beq (countSumsetSols 2 6) (fibNat 5) &&
  Nat.beq (countSumsetSols 2 7) (fibNat 6) &&
  Nat.beq (countSumsetSols 2 8) (fibNat 7) &&
  Nat.beq (countSumsetSols 2 9) (fibNat 8) &&
  -- d = 3 Tribonacci: n = 1..9 -> 0, 0, 1, 1, 2, 4, 7, 13, 24
  Nat.beq (countSumsetSols 3 1) 0 &&
  Nat.beq (countSumsetSols 3 2) 0 &&
  Nat.beq (countSumsetSols 3 3) 1 &&
  Nat.beq (countSumsetSols 3 4) 1 &&
  Nat.beq (countSumsetSols 3 5) 2 &&
  Nat.beq (countSumsetSols 3 6) 4 &&
  Nat.beq (countSumsetSols 3 7) 7 &&
  Nat.beq (countSumsetSols 3 8) 13 &&
  Nat.beq (countSumsetSols 3 9) 24 &&
  -- A_d^2 = {0..2d-2} (n = 2d-1): exact 2^(d-2) for d = 2, 3, 4, 5, 6
  Nat.beq (countSumsetSols 2 3) 1 &&
  Nat.beq (countSumsetSols 3 5) 2 &&
  Nat.beq (countSumsetSols 4 7) 4 &&
  Nat.beq (countSumsetSols 5 9) 8 &&
  Nat.beq (countSumsetSols 6 11) 16

theorem dbonacci_and_ad2_kernel_cert : dBonacciCertBool = true := rfl

/-- Theorem 3a (Subadditive-Length Power Semigroup B_l(S) Closure & Bornology Equivalence):
    For any subadditive length l : S -> Nat (l(x*y) <= l(x) + l(y)),
    l-bounded sets are closed under subsets, binary unions, and setwise products;
    moreover, two lengths l1, l2 with mutual ball-containment maps f, g define
    the EXACT SAME bounded-subset family B_{l1}(S) = B_{l2}(S). -/
theorem subadditive_bornology_laws {S : Type} (mul : S → S → S)
    (l1 l2 : S → Nat)
    (hsub : ∀ x y, l1 (mul x y) ≤ l1 x + l1 y)
    (f g : Nat → Nat)
    (hfg1 : ∀ R x, l1 x ≤ R → l2 x ≤ f R)
    (hfg2 : ∀ R x, l2 x ≤ R → l1 x ≤ g R) :
    -- (1) Union closure
    (∀ (X Y : S → Prop) R1 R2, (∀ x, X x → l1 x ≤ R1) → (∀ y, Y y → l1 y ≤ R2) →
      ∀ z, (X z ∨ Y z) → l1 z ≤ max R1 R2) ∧
    -- (2) Product closure
    (∀ (X Y : S → Prop) R1 R2, (∀ x, X x → l1 x ≤ R1) → (∀ y, Y y → l1 y ≤ R2) →
      ∀ x y, X x → Y y → l1 (mul x y) ≤ R1 + R2) ∧
    -- (3) Exact bornology equality B_{l1}(S) = B_{l2}(S)
    (∀ (X : S → Prop), (∃ R, ∀ x, X x → l1 x ≤ R) ↔ (∃ R, ∀ x, X x → l2 x ≤ R)) := by
  refine ⟨?_, ?_, ?_⟩
  · intro X Y R1 R2 h1 h2 z hz
    rcases hz with hx | hy
    · have := h1 z hx; omega
    · have := h2 z hy; omega
  · intro X Y R1 R2 h1 h2 x y hx hy
    have h1x := h1 x hx
    have h2y := h2 y hy
    have hxy := hsub x y
    omega
  · intro X
    constructor
    · rintro ⟨R, hR⟩
      exact ⟨f R, fun x hx => hfg1 R x (hR x hx)⟩
    · rintro ⟨R, hR⟩
      exact ⟨g R, fun x hx => hfg2 R x (hR x hx)⟩

/-- Theorem 3b (Exact Parabolic Automorphism Classification of B_{|x|}(Z^2) inside GL_2(Z)):
    For any integer matrix [[a, b], [c, d]] with ad - bc in {-1, 1},
    if |b * y| <= R for all y in Z (i.e. image of {(0, y)} is |x|-bounded),
    then b = 0 and a * d in {-1, 1} (so a, d in {-1, 1})! -/
theorem parabolic_aut_gl2_char (a b c d : Int) (R : Nat)
    (hdet : a * d - b * c = 1 ∨ a * d - b * c = -1)
    (hbdd : ∀ y : Int, (b * y).natAbs ≤ R) :
    b = 0 ∧ (a * d = 1 ∨ a * d = -1) := by
  have hb0 : b = 0 := by
    have htest := hbdd ((R : Int) + 1)
    -- If b != 0, then b.natAbs >= 1, so (b * (R + 1)).natAbs = b.natAbs * (R + 1) >= R + 1 > R!
    have hmul : (b * ((R : Int) + 1)).natAbs = b.natAbs * (R + 1) := by
      rw [Int.natAbs_mul]
      have : ((R : Int) + 1).natAbs = R + 1 := by omega
      rw [this]
    rw [hmul] at htest
    have hbn0 : b.natAbs = 0 := by
      cases hba : b.natAbs with
      | zero => rfl
      | succ k =>
        rw [hba] at htest
        have hge : (k + 1) * (R + 1) ≥ 1 * (R + 1) := Nat.mul_le_mul_right (R + 1) (by omega)
        omega
    exact Int.natAbs_eq_zero.mp hbn0
  refine ⟨hb0, ?_⟩
  rw [hb0, Int.zero_mul, Int.sub_zero] at hdet
  exact hdet

/-!
  Theorem 4 (0-Axiom Minimal Order-2 Non-Cancellative Boundary Counterexamples):
  Encodes the 3 non-empty subsets of {0, 1} as bitmasks 1={0}, 2={1}, 3={0,1}.
  Certifies that the transposition phiSwap (1->1, 2->3, 3->2), which maps the
  singleton {1} to the 2-element set {0,1}, is a valid global semigroup automorphism
  of P(R_2) (left-cancellative only), P(L_2) (right-cancellative only), and
  P(Z_2) (commutative non-cancellative)!
-/

def phiSwap (m : Nat) : Nat :=
  if Nat.beq m 1 then 1 else if Nat.beq m 2 then 3 else 2

def setProd2 (op : Nat → Nat → Nat) (mx my : Nat) : Nat :=
  let has (m i : Nat) : Bool := if Nat.beq i 0 then Nat.beq (m % 2) 1 else Nat.beq ((m / 2) % 2) 1
  let bit (v : Nat) : Nat := if Nat.beq v 0 then 1 else 2
  let b00 := if has mx 0 && has my 0 then bit (op 0 0) else 0
  let b01 := if has mx 0 && has my 1 then bit (op 0 1) else 0
  let b10 := if has mx 1 && has my 0 then bit (op 1 0) else 0
  let b11 := if has mx 1 && has my 1 then bit (op 1 1) else 0
  -- Bitwise union of values in {0, 1, 2}
  let has0 := Nat.beq b00 1 || Nat.beq b01 1 || Nat.beq b10 1 || Nat.beq b11 1
  let has1 := Nat.beq b00 2 || Nat.beq b01 2 || Nat.beq b10 2 || Nat.beq b11 2
  (if has0 then 1 else 0) + (if has1 then 2 else 0)

def allNonEmpty2 (p : Nat → Bool) : Bool :=
  p 1 && p 2 && p 3

def isPowerAuto2 (op : Nat → Nat → Nat) : Bool :=
  -- phiSwap is an involution (hence bijection) and preserves setwise product
  allNonEmpty2 (fun x => Nat.beq (phiSwap (phiSwap x)) x) &&
  allNonEmpty2 (fun x =>
    allNonEmpty2 (fun y =>
      Nat.beq (phiSwap (setProd2 op x y)) (setProd2 op (phiSwap x) (phiSwap y))))

def opR2 (_x y : Nat) : Nat := y
def opL2 (x _y : Nat) : Nat := x
def opZ2 (_x _y : Nat) : Nat := 0

theorem minimal_order2_noncanc_kobayashi_counterexamples :
    (isPowerAuto2 opR2 && isPowerAuto2 opL2 && isPowerAuto2 opZ2 &&
     !Nat.beq (phiSwap 2) 1 && !Nat.beq (phiSwap 2) 2) = true := rfl

end PowerSemigroupsSharp

#print axioms PowerSemigroupsSharp.deletion_solution_family
#print axioms PowerSemigroupsSharp.quadratic_A2_left_cancel_box
#print axioms PowerSemigroupsSharp.ad_squared_solution_char
#print axioms PowerSemigroupsSharp.quadratic_A2_exact_two_solutions
#print axioms PowerSemigroupsSharp.degree1_impossible_on_pos_nat
#print axioms PowerSemigroupsSharp.dbonacci_and_ad2_kernel_cert
#print axioms PowerSemigroupsSharp.subadditive_bornology_laws
#print axioms PowerSemigroupsSharp.parabolic_aut_gl2_char
#print axioms PowerSemigroupsSharp.minimal_order2_noncanc_kobayashi_counterexamples

