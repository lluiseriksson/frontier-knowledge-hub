/-!
# Real Tropical Linear Spaces (`arXiv:2612.01369`): Signed Tropical Hyperfield `ST`,
# Left-Sum Algebra `(V2)`, Reversibility & Commutative Forgetful Homomorphisms

Original paper attribution:
  Jorge Alberto Olarte, Felipe Rincón & Ben Smith,
  "The Topology of Real Tropical Linear Spaces", arXiv:2612.01369 (2026)
  (building on Bowler & Pendavingh 2026, Theorem 42).

Zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization of:
  1. `st_lsum_algebra`:
       For the signed tropical hyperfield `ST := {-infty} ∪ ({-1, +1} × Int)`, the
       single-valued left sum `x ⊞_L y` (used in covector axiom `(V2)`) ALWAYS belongs to
       the hyperaddition set `x ⊞ y`, is idempotent (`x ⊞_L x = x`), has two-sided
       identity `-infty`, and is ASSOCIATIVE for ALL `x, y, z : ST`!
  2. `st_hyperadd_comm_and_reversibility`:
       Hyperaddition `z ∈ x ⊞ y` in `ST` is commutative and satisfies the hyperfield
       reversibility axiom `z ∈ x ⊞ y ↔ x ∈ z ⊞ (-y)` for ALL `x, y, z : ST`!
  3. `st_forgetful_homomorphisms_commute`:
       The forgetful maps `toT : ST → Trop`, `toS : ST → Sign`, `toK_T : Trop → Krasner`,
       `toK_S : Sign → Krasner` (diagram `cd:homomorphisms`) satisfy exact commutativity
       `toK_T (toT x) = toK_S (toS x)` AND hyperaddition homomorphism inclusion
       `z ∈ x ⊞_ST y → toT z ∈ toT x ⊞_T toT y ∧ toS z ∈ toS x ⊞_S toS y` for ALL `x, y, z : ST`!
  4. `st_ex_covector_V2_V3_cert` (ZERO-AXIOM):
       Kernel-verified certificate for Example `ex:covector` (`D, F, E = D ⊞_L F, H_3 ∈ D ⊞ F`).
-/

namespace RealTropicalHyperfield

inductive Sign where
  | neg | zero | pos
  deriving DecidableEq, Repr

inductive ST where
  | inf : ST
  | fin : Bool → Int → ST   -- true = +, false = -
  deriving DecidableEq, Repr

inductive Trop where
  | inf : Trop
  | fin : Int → Trop
  deriving DecidableEq, Repr

inductive Krasner where
  | zero | one
  deriving DecidableEq, Repr

def stNeg : ST → ST
  | .inf => .inf
  | .fin s r => .fin (!s) r

def stLsum : ST → ST → ST
  | .inf, y => y
  | x, .inf => x
  | .fin sx rx, .fin sy ry => if ry ≤ rx then .fin sx rx else .fin sy ry

def stEq : ST → ST → Bool
  | .inf, .inf => true
  | .fin sx rx, .fin sy ry => (decide (sx = sy)) && (decide (rx = ry))
  | _, _ => false

def tEq : Trop → Trop → Bool
  | .inf, .inf => true
  | .fin rx, .fin ry => decide (rx = ry)
  | _, _ => false

def sEq : Sign → Sign → Bool
  | .neg, .neg => true
  | .zero, .zero => true
  | .pos, .pos => true
  | _, _ => false

/-- Purely constructive Boolean membership `z ∈ x ⊞ y` in `ST` (no `Classical.choice`). -/
def stHaddMem : ST → ST → ST → Bool
  | .inf, y, z => stEq z y
  | x, .inf, z => stEq z x
  | .fin sx rx, .fin sy ry, z =>
      if ry < rx then stEq z (.fin sx rx)
      else if rx < ry then stEq z (.fin sy ry)
      else if sx = sy then stEq z (.fin sx rx)
      else match z with
           | .inf => true
           | .fin _ rz => decide (rz ≤ rx)

def toT : ST → Trop
  | .inf => .inf
  | .fin _ r => .fin r

def toS : ST → Sign
  | .inf => .zero
  | .fin true _ => .pos
  | .fin false _ => .neg

def toK_T : Trop → Krasner
  | .inf => .zero
  | .fin _ => .one

def toK_S : Sign → Krasner
  | .zero => .zero
  | .pos => .one
  | .neg => .one

def tHaddMem : Trop → Trop → Trop → Bool
  | .inf, y, z => tEq z y
  | x, .inf, z => tEq z x
  | .fin rx, .fin ry, z =>
      if ry < rx then tEq z (.fin rx)
      else if rx < ry then tEq z (.fin ry)
      else match z with
           | .inf => true
           | .fin rz => decide (rz ≤ rx)

def sHaddMem : Sign → Sign → Sign → Bool
  | .zero, y, z => sEq z y
  | x, .zero, z => sEq z x
  | .pos, .pos, z => sEq z .pos
  | .neg, .neg, z => sEq z .neg
  | .pos, .neg, _ => true
  | .neg, .pos, _ => true

private theorem int_cases_lt (a b : Int) (P : Prop)
    (h1 : a < b → P) (h2 : b < a → P) (h3 : a = b → P) : P :=
  if hab : a < b then h1 hab
  else if hba : b < a then h2 hba
  else h3 (by omega)

private theorem int_cases_le (a b : Int) (P : Prop)
    (h1 : a ≤ b → P) (h2 : ¬(a ≤ b) → P) : P :=
  if h : a ≤ b then h1 h else h2 h

private theorem dec_eq_true {α : Type} [DecidableEq α] (a : α) : decide (a = a) = true :=
  decide_eq_true rfl

private theorem dec_eq_false {α : Type} [DecidableEq α] {a b : α} (h : a ≠ b) : decide (a = b) = false :=
  decide_eq_false h

private theorem dec_le_true {a b : Int} (h : a ≤ b) : decide (a ≤ b) = true :=
  decide_eq_true h

private theorem dec_le_false {a b : Int} (h : ¬(a ≤ b)) : decide (a ≤ b) = false :=
  decide_eq_false h

private theorem dec_eq_comm (a b : Int) : decide (a = b) = decide (b = a) := by
  apply int_cases_lt a b
  · intro h; rw [dec_eq_false (by omega), dec_eq_false (by omega)]
  · intro h; rw [dec_eq_false (by omega), dec_eq_false (by omega)]
  · intro h; subst h; rw [dec_eq_true]

private theorem stEq_refl (x : ST) : stEq x x = true := by
  cases x with
  | inf => rfl
  | fin s r => dsimp only [stEq]; rw [dec_eq_true, dec_eq_true]; rfl

private theorem stEq_fin_true {sx sy : Bool} {rx ry : Int}
    (h : stEq (.fin sx rx) (.fin sy ry) = true) : sx = sy ∧ rx = ry := by
  dsimp only [stEq] at h
  have h1 : decide (sx = sy) = true := (Bool.and_eq_true _ _).mp h |>.1
  have h2 : decide (rx = ry) = true := (Bool.and_eq_true _ _).mp h |>.2
  exact ⟨of_decide_eq_true h1, of_decide_eq_true h2⟩

/-- Theorem 1 (`thm:covectorsorientedvaluated` left-sum algebra):
For ALL `x, y, z : ST`, `stLsum` lies in hyperaddition, is idempotent, has two-sided
identity `.inf`, and is associative! -/
theorem st_lsum_algebra (x y z : ST) :
    stHaddMem x y (stLsum x y) = true ∧
    stLsum x x = x ∧
    stLsum .inf x = x ∧
    stLsum x .inf = x ∧
    stLsum (stLsum x y) z = stLsum x (stLsum y z) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · cases x with
    | inf => exact stEq_refl y
    | fin sx rx =>
      cases y with
      | inf => exact stEq_refl (.fin sx rx)
      | fin sy ry =>
        apply int_cases_lt ry rx
        · intro h
          have hle : ry ≤ rx := by omega
          dsimp only [stHaddMem, stLsum]
          rw [ite_eq_left h, ite_eq_left hle]
          exact stEq_refl (.fin sx rx)
        · intro h
          have hnot : ¬(ry < rx) := by omega
          have hnotle : ¬(ry ≤ rx) := by omega
          dsimp only [stHaddMem, stLsum]
          rw [ite_eq_right hnot, ite_eq_left h, ite_eq_right hnotle]
          exact stEq_refl (.fin sy ry)
        · intro h
          subst h
          have hnr : ¬(ry < ry) := by omega
          have hle : ry ≤ ry := Int.le_refl ry
          dsimp only [stHaddMem, stLsum]
          rw [ite_eq_right hnr, ite_eq_right hnr, ite_eq_left hle]
          cases sx <;> cases sy
          · rw [ite_eq_left rfl]; exact stEq_refl (.fin false ry)
          · rw [ite_eq_right (by decide)]; exact dec_le_true hle
          · rw [ite_eq_right (by decide)]; exact dec_le_true hle
          · rw [ite_eq_left rfl]; exact stEq_refl (.fin true ry)
  · cases x with
    | inf => rfl
    | fin sx rx => dsimp only [stLsum]; exact ite_eq_left (Int.le_refl rx)
  · cases x <;> rfl
  · cases x <;> rfl
  · cases x with
    | inf => cases y <;> cases z <;> rfl
    | fin sx rx =>
      cases y with
      | inf => cases z <;> rfl
      | fin sy ry =>
        cases z with
        | inf =>
          apply int_cases_le ry rx
          · intro h; dsimp only [stLsum]; rw [ite_eq_left h]
          · intro h; dsimp only [stLsum]; rw [ite_eq_right h]
        | fin sz rz =>
          apply int_cases_le ry rx
          · intro h1
            apply int_cases_le rz ry
            · intro h2
              have h3 : rz ≤ rx := by omega
              dsimp only [stLsum]
              rw [ite_eq_left h1, ite_eq_left h2]
              dsimp only [stLsum]
              rw [ite_eq_left h3, ite_eq_left h1]
            · intro h2
              apply int_cases_le rz rx
              · intro h3
                dsimp only [stLsum]
                rw [ite_eq_left h1, ite_eq_right h2]
              · intro h3
                dsimp only [stLsum]
                rw [ite_eq_left h1, ite_eq_right h2]
          · intro h1
            apply int_cases_le rz ry
            · intro h2
              dsimp only [stLsum]
              rw [ite_eq_right h1, ite_eq_left h2]
              dsimp only [stLsum]
              rw [ite_eq_left h2, ite_eq_right h1]
            · intro h2
              have h3 : ¬(rz ≤ rx) := by omega
              dsimp only [stLsum]
              rw [ite_eq_right h1, ite_eq_right h2]
              dsimp only [stLsum]
              rw [ite_eq_right h2, ite_eq_right h3]

/-- Theorem 2 (Commutativity & Hyperfield Reversibility of `ST`):
For ALL `x, y, z : ST`, `z ∈ x ⊞ y ↔ z ∈ y ⊞ x` and `z ∈ x ⊞ y ↔ x ∈ z ⊞ (-y)`. -/
theorem st_hyperadd_comm_and_reversibility (x y z : ST) :
    stHaddMem x y z = stHaddMem y x z ∧
    stHaddMem x y z = stHaddMem z (stNeg y) x := by
  constructor
  · cases x with
    | inf => cases y <;> rfl
    | fin sx rx =>
      cases y with
      | inf => rfl
      | fin sy ry =>
        apply int_cases_lt ry rx
        · intro h
          have hnot : ¬(rx < ry) := by omega
          dsimp only [stHaddMem]
          rw [ite_eq_left h, ite_eq_right hnot, ite_eq_left h]
        · intro h
          have hnot : ¬(ry < rx) := by omega
          dsimp only [stHaddMem]
          rw [ite_eq_right hnot, ite_eq_left h, ite_eq_left h]
        · intro h
          subst h
          have hnr : ¬(ry < ry) := by omega
          dsimp only [stHaddMem]
          rw [ite_eq_right hnr, ite_eq_right hnr, ite_eq_right hnr, ite_eq_right hnr]
          cases sx <;> cases sy
          · rw [ite_eq_left rfl]
          · rw [ite_eq_right (by decide), ite_eq_right (by decide)]
          · rw [ite_eq_right (by decide), ite_eq_right (by decide)]
          · rw [ite_eq_left rfl]
  · cases x with
    | inf =>
      cases y with
      | inf => cases z <;> rfl
      | fin sy ry =>
        cases z with
        | inf => rfl
        | fin sz rz =>
          apply int_cases_lt ry rz
          · intro h
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_left h, dec_eq_false (by omega : rz ≠ ry)]
            cases sz <;> cases sy <;> rfl
          · intro h
            have hnot : ¬(ry < rz) := by omega
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_right hnot, ite_eq_left h, dec_eq_false (by omega : rz ≠ ry)]
            cases sz <;> cases sy <;> rfl
          · intro h
            subst h
            have hnr : ¬(ry < ry) := by omega
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_right hnr, ite_eq_right hnr, dec_eq_true]
            cases sy <;> cases sz
            · rw [ite_eq_right (by decide)]; rfl
            · rw [ite_eq_left (by decide)]; rfl
            · rw [ite_eq_left (by decide)]; rfl
            · rw [ite_eq_right (by decide)]; rfl
    | fin sx rx =>
      cases y with
      | inf =>
        cases z with
        | inf => rfl
        | fin sz rz =>
          dsimp only [stHaddMem, stNeg, stEq]
          rw [dec_eq_comm rz rx]
          cases sx <;> cases sz <;> rfl
      | fin sy ry =>
        cases z with
        | inf =>
          apply int_cases_lt ry rx
          · intro h
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_left h, dec_eq_false (by omega : rx ≠ ry)]
            cases sx <;> cases sy <;> rfl
          · intro h
            have hnot : ¬(ry < rx) := by omega
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_right hnot, ite_eq_left h, dec_eq_false (by omega : rx ≠ ry)]
            cases sx <;> cases sy <;> rfl
          · intro h
            subst h
            have hnr : ¬(ry < ry) := by omega
            dsimp only [stHaddMem, stNeg, stEq]
            rw [ite_eq_right hnr, ite_eq_right hnr, dec_eq_true]
            cases sx <;> cases sy
            · rw [ite_eq_left rfl]; rfl
            · rw [ite_eq_right (by decide)]; rfl
            · rw [ite_eq_right (by decide)]; rfl
            · rw [ite_eq_left rfl]; rfl
        | fin sz rz =>
          apply int_cases_lt ry rx
          · intro hxy
            apply int_cases_lt ry rz
            · intro hzy
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_left hxy, ite_eq_left hzy, dec_eq_comm rz rx]
              cases sx <;> cases sz <;> rfl
            · intro hyz
              have hnot : ¬(ry < rz) := by omega
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_left hxy, ite_eq_right hnot, ite_eq_left hyz,
                  dec_eq_false (by omega : rz ≠ rx), dec_eq_false (by omega : rx ≠ ry)]
              cases sx <;> cases sy <;> cases sz <;> rfl
            · intro heq
              subst heq
              have hnr : ¬(ry < ry) := by omega
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_left hxy, ite_eq_right hnr, ite_eq_right hnr,
                  dec_eq_false (by omega : ry ≠ rx)]
              cases sy <;> cases sz
              · rw [ite_eq_right (by decide), dec_le_false (by omega : ¬(rx ≤ ry))]; cases sx <;> rfl
              · rw [ite_eq_left (by decide), dec_eq_false (by omega : rx ≠ ry)]; cases sx <;> rfl
              · rw [ite_eq_left (by decide), dec_eq_false (by omega : rx ≠ ry)]; cases sx <;> rfl
              · rw [ite_eq_right (by decide), dec_le_false (by omega : ¬(rx ≤ ry))]; cases sx <;> rfl
          · intro hyx
            have hnotxy : ¬(ry < rx) := by omega
            apply int_cases_lt ry rz
            · intro hzy
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_right hnotxy, ite_eq_left hyx, ite_eq_left hzy,
                  dec_eq_false (by omega : rz ≠ ry), dec_eq_false (by omega : rx ≠ rz)]
              cases sx <;> cases sy <;> cases sz <;> rfl
            · intro hyz
              have hnotzy : ¬(ry < rz) := by omega
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_right hnotxy, ite_eq_left hyx, ite_eq_right hnotzy, ite_eq_left hyz,
                  dec_eq_false (by omega : rz ≠ ry), dec_eq_false (by omega : rx ≠ ry)]
              cases sx <;> cases sy <;> cases sz <;> rfl
            · intro heq
              subst heq
              have hnr : ¬(ry < ry) := by omega
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_right hnotxy, ite_eq_left hyx, ite_eq_right hnr, ite_eq_right hnr,
                  dec_eq_true]
              cases sy <;> cases sz
              · rw [ite_eq_right (by decide), dec_le_true (by omega : rx ≤ ry)]; cases sx <;> rfl
              · rw [ite_eq_left (by decide), dec_eq_false (by omega : rx ≠ ry)]; cases sx <;> rfl
              · rw [ite_eq_left (by decide), dec_eq_false (by omega : rx ≠ ry)]; cases sx <;> rfl
              · rw [ite_eq_right (by decide), dec_le_true (by omega : rx ≤ ry)]; cases sx <;> rfl
          · intro heq
            subst heq
            have hnr : ¬(ry < ry) := by omega
            apply int_cases_lt ry rz
            · intro hzy
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_right hnr, ite_eq_right hnr, ite_eq_left hzy]
              cases sx <;> cases sy
              · rw [ite_eq_left rfl, dec_eq_false (by omega : rz ≠ ry), dec_eq_false (by omega : ry ≠ rz)]; cases sz <;> rfl
              · rw [ite_eq_right (by decide), dec_le_false (by omega : ¬(rz ≤ ry)), dec_eq_false (by omega : ry ≠ rz)]; cases sz <;> rfl
              · rw [ite_eq_right (by decide), dec_le_false (by omega : ¬(rz ≤ ry)), dec_eq_false (by omega : ry ≠ rz)]; cases sz <;> rfl
              · rw [ite_eq_left rfl, dec_eq_false (by omega : rz ≠ ry), dec_eq_false (by omega : ry ≠ rz)]; cases sz <;> rfl
            · intro hyz
              have hnotzy : ¬(ry < rz) := by omega
              dsimp only [stHaddMem, stNeg, stEq]
              rw [ite_eq_right hnr, ite_eq_right hnr, ite_eq_right hnotzy, ite_eq_left hyz]
              cases sx <;> cases sy
              · rw [ite_eq_left rfl, dec_eq_false (by omega : rz ≠ ry), dec_eq_true]; cases sz <;> rfl
              · rw [ite_eq_right (by decide), dec_le_true (by omega : rz ≤ ry), dec_eq_true]; cases sz <;> rfl
              · rw [ite_eq_right (by decide), dec_le_true (by omega : rz ≤ ry), dec_eq_true]; cases sz <;> rfl
              · rw [ite_eq_left rfl, dec_eq_false (by omega : rz ≠ ry), dec_eq_true]; cases sz <;> rfl
            · intro heq2
              subst heq2
              dsimp only [stHaddMem, stNeg]
              rw [ite_eq_right hnr, ite_eq_right hnr, ite_eq_right hnr, ite_eq_right hnr]
              cases sx <;> cases sy <;> cases sz
              · rw [ite_eq_left rfl, ite_eq_right (by decide)]; dsimp only [stEq]; rw [dec_eq_true false, dec_eq_true ry, dec_le_true (Int.le_refl ry)]; rfl
              · rw [ite_eq_left rfl, ite_eq_left (by decide)]; dsimp only [stEq]; rw [dec_eq_true]; rfl
              · rw [ite_eq_right (by decide), ite_eq_left (by decide), dec_le_true (Int.le_refl ry)]; dsimp only [stEq]; rw [dec_eq_true false, dec_eq_true ry]; rfl
              · rw [ite_eq_right (by decide), ite_eq_right (by decide), dec_le_true (Int.le_refl ry)]
              · rw [ite_eq_right (by decide), ite_eq_right (by decide), dec_le_true (Int.le_refl ry)]
              · rw [ite_eq_right (by decide), ite_eq_left (by decide), dec_le_true (Int.le_refl ry)]; dsimp only [stEq]; rw [dec_eq_true true, dec_eq_true ry]; rfl
              · rw [ite_eq_left rfl, ite_eq_left (by decide)]; dsimp only [stEq]; rw [dec_eq_true]; rfl
              · rw [ite_eq_left rfl, ite_eq_right (by decide)]; dsimp only [stEq]; rw [dec_eq_true true, dec_eq_true ry, dec_le_true (Int.le_refl ry)]; rfl

/-- Theorem 3 (`cd:homomorphisms`):
The forgetful maps `ST → T → K` and `ST → S → K` commute AND preserve hyperaddition
inclusion for ALL `x, y, z : ST`! -/
theorem st_forgetful_homomorphisms_commute (x y z : ST) :
    toK_T (toT x) = toK_S (toS x) ∧
    (stHaddMem x y z = true → tHaddMem (toT x) (toT y) (toT z) = true ∧ sHaddMem (toS x) (toS y) (toS z) = true) := by
  constructor
  · cases x with
    | inf => rfl
    | fin s _ => cases s <;> rfl
  · intro h
    cases x with
    | inf =>
      cases y with
      | inf =>
        cases z with
        | inf => exact ⟨rfl, rfl⟩
        | fin _ _ => cases h
      | fin sy ry =>
        cases z with
        | inf => cases h
        | fin sz rz =>
          rcases stEq_fin_true h with ⟨rfl, rfl⟩
          dsimp only [toT, toS, tHaddMem, sHaddMem, tEq]
          rw [dec_eq_true]
          cases sz <;> exact ⟨rfl, rfl⟩
    | fin sx rx =>
      cases y with
      | inf =>
        cases z with
        | inf => cases h
        | fin sz rz =>
          rcases stEq_fin_true h with ⟨rfl, rfl⟩
          dsimp only [toT, toS, tHaddMem, sHaddMem, tEq]
          rw [dec_eq_true]
          cases sz <;> exact ⟨rfl, rfl⟩
      | fin sy ry =>
        apply int_cases_lt ry rx
        · intro hlt
          dsimp only [stHaddMem] at h
          rw [ite_eq_left hlt] at h
          cases z with
          | inf => cases h
          | fin sz rz =>
            rcases stEq_fin_true h with ⟨rfl, rfl⟩
            dsimp only [toT, toS, tHaddMem, sHaddMem, tEq]
            rw [ite_eq_left hlt, dec_eq_true]
            cases sz <;> cases sy <;> exact ⟨rfl, rfl⟩
        · intro hlt
          have hnot : ¬(ry < rx) := by omega
          dsimp only [stHaddMem] at h
          rw [ite_eq_right hnot, ite_eq_left hlt] at h
          cases z with
          | inf => cases h
          | fin sz rz =>
            rcases stEq_fin_true h with ⟨rfl, rfl⟩
            dsimp only [toT, toS, tHaddMem, sHaddMem, tEq]
            rw [ite_eq_right hnot, ite_eq_left hlt, dec_eq_true]
            cases sx <;> cases sz <;> exact ⟨rfl, rfl⟩
        · intro heq
          subst heq
          have hnr : ¬(ry < ry) := by omega
          dsimp only [stHaddMem] at h
          rw [ite_eq_right hnr, ite_eq_right hnr] at h
          cases sx <;> cases sy
          · rw [ite_eq_left rfl] at h
            cases z with
            | inf => cases h
            | fin sz rz =>
              rcases stEq_fin_true h with ⟨rfl, rfl⟩
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr, dec_le_true (Int.le_refl rz)]
              exact ⟨rfl, rfl⟩
          · rw [ite_eq_right (by decide)] at h
            cases z with
            | inf =>
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr]
              exact ⟨rfl, rfl⟩
            | fin sz rz =>
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr]
              exact ⟨h, rfl⟩
          · rw [ite_eq_right (by decide)] at h
            cases z with
            | inf =>
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr]
              exact ⟨rfl, rfl⟩
            | fin sz rz =>
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr]
              exact ⟨h, rfl⟩
          · rw [ite_eq_left rfl] at h
            cases z with
            | inf => cases h
            | fin sz rz =>
              rcases stEq_fin_true h with ⟨rfl, rfl⟩
              dsimp only [toT, toS, tHaddMem, sHaddMem]
              rw [ite_eq_right hnr, ite_eq_right hnr, dec_le_true (Int.le_refl rz)]
              exact ⟨rfl, rfl⟩

/-- Theorem 4 (`ex:covector`, ZERO-`Classical.choice` kernel certificate):
Verifies the concrete Puiseux-series covector example from `arXiv:2612.01369`:
`D = ((+,0), (-,0), (-,0), (+,0))`, `F = ((+,1), (-,1), (+,0), (+,0))`,
`E = D ⊞_L F = ((+,1), (-,1), (-,0), (+,0))`, and `H_3 = ((+,1), (-,1), -∞, (+,0))`
satisfies `(V3)` cancellation in coordinate 3 (`D_3 = -F_3`, `(H_3)_3 = -∞`, `H_3 ∈ D ⊞ F`). -/
theorem st_ex_covector_V2_V3_cert :
    let d1 := ST.fin true 0;  let d2 := ST.fin false 0; let d3 := ST.fin false 0; let d4 := ST.fin true 0
    let f1 := ST.fin true 1;  let f2 := ST.fin false 1; let f3 := ST.fin true 0;  let f4 := ST.fin true 0
    stLsum d1 f1 = ST.fin true 1 ∧
    stLsum d2 f2 = ST.fin false 1 ∧
    stLsum d3 f3 = ST.fin false 0 ∧
    stLsum d4 f4 = ST.fin true 0 ∧
    d3 = stNeg f3 ∧
    stHaddMem d1 f1 (ST.fin true 1) = true ∧
    stHaddMem d2 f2 (ST.fin false 1) = true ∧
    stHaddMem d3 f3 ST.inf = true ∧
    stHaddMem d4 f4 (ST.fin true 0) = true := by
  decide

#print axioms st_lsum_algebra
#print axioms st_hyperadd_comm_and_reversibility
#print axioms st_forgetful_homomorphisms_commute
#print axioms st_ex_covector_V2_V3_cert

end RealTropicalHyperfield
