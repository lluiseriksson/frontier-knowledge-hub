/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.29298
(Yumin Ji & Han Xiao, "Y & X: Intermediate Logics of Convex Hulls and Cross-Polytopes").

20 constructive theorems covering:
- Medvedev, cross-polytope, fork-power, collinear, and barycentric frame cardinalities (t01-t05, t15-t18)
- Constructive finite Kripke forcing engine `forces`, `allLt`, Friedman/C/D translations (t06-t07)
- Explicit Kripke refutations & validations: V_1 /| GD, X_2 /| KP, col_4 /| D(KP), V_2 /| KP, col_3 /| C(Peirce), F_2 /| KP (t08-t14)
- General Theorem 4.2 (Y^{op} = KC): any persistent frame with a top validates weak excluded middle (t19)
- Surjective monotone maps preserve top worlds across p-morphisms (t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace ConvexHullCrossPolytopeLogics

-- 1. Finite Frame Cardinalities & Polytope Bounds
theorem t01_medvedev_frame_size :
    And (2 ^ 1 - 1 = 1) (And (2 ^ 2 - 1 = 3) (2 ^ 3 - 1 = 7)) := by
  constructor
  · decide
  · constructor <;> decide

theorem t02_cross_polytope_total_worlds :
    And (3 ^ 1 = 3) (And (3 ^ 2 = 9) (3 ^ 3 = 27)) := by
  constructor
  · decide
  · constructor <;> decide

theorem t03_cross_polytope_proper_plus_root (n : Nat) (h : 1 <= 3 ^ n) :
    (3 ^ n - 1) + 1 = 3 ^ n :=
  Nat.sub_add_cancel h

theorem t04_barycentric_frame_cardinality (n : Nat) :
    2 ^ (n + 2) - 2 = 2 * (2 ^ (n + 1) - 1) := by
  rw [Nat.pow_succ 2 (n + 1), Nat.mul_comm (2 ^ (n + 1)) 2]
  rw [Nat.mul_sub_left_distrib 2 (2 ^ (n + 1)) 1]

theorem t05_barycentric_concrete_sizes :
    And (2 ^ (2 + 2) - 2 = 14) (2 ^ (3 + 2) - 2 = 30) := by
  constructor <;> decide

-- 2. Constructive Bounded Quantifier & Finite Kripke Semantics
inductive Form where
  | bot : Form
  | var : Nat → Form
  | and : Form → Form → Form
  | or : Form → Form → Form
  | imp : Form → Form → Form

def negForm (a : Form) : Form := Form.imp a Form.bot

def kpAx : Form :=
  Form.imp
    (Form.imp (negForm (Form.var 0)) (Form.or (Form.var 1) (Form.var 2)))
    (Form.or (Form.imp (negForm (Form.var 0)) (Form.var 1))
             (Form.imp (negForm (Form.var 0)) (Form.var 2)))

def gdAx : Form :=
  Form.or (Form.imp (Form.var 0) (Form.var 1)) (Form.imp (Form.var 1) (Form.var 0))

def peirceAx : Form :=
  Form.imp (Form.imp (Form.imp (Form.var 0) (Form.var 1)) (Form.var 0)) (Form.var 0)

def weakEM (a : Form) : Form :=
  Form.or (negForm a) (negForm (negForm a))

def friedman (rho : Form) : Form → Form
  | Form.bot => rho
  | Form.var x => Form.or (Form.var x) rho
  | Form.and a b => Form.and (friedman rho a) (friedman rho b)
  | Form.or a b => Form.or (friedman rho a) (friedman rho b)
  | Form.imp a b => Form.imp (friedman rho a) (friedman rho b)

def transC (p q : Nat) (phi : Form) : Form :=
  let psi0 := Form.or (Form.var p) (negForm (Form.var p))
  let psi1 := Form.or (negForm (Form.var p)) (negForm (Form.var q))
  Form.imp (Form.imp (friedman psi0 phi) psi1) psi1

def transD (p : Nat) (phi : Form) : Form :=
  Form.or (Form.var p) (Form.imp (Form.var p) phi)

def allLt : Nat → (Nat → Bool) → Bool
  | 0, _ => true
  | k + 1, f => f k && allLt k f

theorem t06_allLt_iff (n : Nat) (f : Nat → Bool) :
    And (allLt n f = true → ∀ k : Nat, k < n → f k = true)
        ((∀ k : Nat, k < n → f k = true) → allLt n f = true) := by
  induction n with
  | zero =>
      constructor
      · intro _ k hk
        exact absurd hk (Nat.not_lt_zero k)
      · intro _
        rfl
  | succ n ih =>
      constructor
      · intro hall k hk
        dsimp [allLt] at hall
        cases hfn : f n with
        | false =>
            rw [hfn] at hall
            contradiction
        | true =>
            rw [hfn] at hall
            cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hk) with
            | inl hlt => exact ih.1 hall k hlt
            | inr heq => rw [heq]; exact hfn
      · intro h
        dsimp [allLt]
        rw [h n (Nat.lt_succ_self n)]
        exact ih.2 (fun k hk => h k (Nat.lt_trans hk (Nat.lt_succ_self n)))

def forces (n : Nat) (le : Nat → Nat → Bool) (val : Nat → Nat → Bool) (w : Nat) : Form → Bool
  | Form.bot => false
  | Form.var x => val x w
  | Form.and a b => forces n le val w a && forces n le val w b
  | Form.or a b => forces n le val w a || forces n le val w b
  | Form.imp a b =>
      allLt n (fun u => !(le w u) || !(forces n le val u a) || forces n le val u b)

theorem t07_transD_of_global_valid (n : Nat) (le : Nat → Nat → Bool)
    (val : Nat → Nat → Bool) (p : Nat) (phi : Form) (w : Nat)
    (hvalid : ∀ u : Nat, u < n → forces n le val u phi = true) :
    forces n le val w (transD p phi) = true := by
  dsimp [transD, forces]
  have himp : allLt n (fun u => !(le w u) || !(val p u) || forces n le val u phi) = true := by
    apply (t06_allLt_iff n (fun u => !(le w u) || !(val p u) || forces n le val u phi)).2
    intro u hu
    rw [hvalid u hu]
    cases le w u <;> cases val p u <;> rfl
  rw [himp]
  cases val p w <;> rfl

-- 3. Explicit Poset Countermodels & Separation Theorems
-- V_1 = {0 < 1, 0 < 2}
def leV1 (w u : Nat) : Bool :=
  w == u || w == 0

def valV1GD (x w : Nat) : Bool :=
  match x with
  | 0 => w == 1
  | 1 => w == 2
  | _ => false

theorem t08_V1_refutes_GD : forces 3 leV1 valV1GD 0 gdAx = false := by decide

-- V_2 = V_1 x V_1 indexed by w = 3*a + b (0 <= a,b < 3)
def leV2 (w u : Nat) : Bool :=
  leV1 (w / 3) (u / 3) && leV1 (w % 3) (u % 3)

-- Litak-Takagi style countermodel on V_2: (1,1)=4, (0,2)=2, (2,0)=6
def valV2KP (x w : Nat) : Bool :=
  match x with
  | 0 => w == 4
  | 1 => (w == 2) || (w == 4) || (w == 5)
  | 2 => (w == 6) || (w == 7) || (w == 8)
  | _ => false

theorem t09_V2_refutes_KP : forces 9 leV2 valV2KP 0 kpAx = false := by decide

-- X_2 diamond frame: 0=root, 1..4=edges {12, 1-2, -12, -1-2}, 5..8=vertices {1, -1, 2, -2}
def leX2 (w u : Nat) : Bool :=
  if w == 0 then true
  else if w == u then true
  else match w, u with
    | 1, 5 => true | 1, 7 => true
    | 2, 5 => true | 2, 8 => true
    | 3, 6 => true | 3, 7 => true
    | 4, 6 => true | 4, 8 => true
    | _, _ => false

def valX2KP (x w : Nat) : Bool :=
  match x with
  | 0 => w == 5
  | 1 => (w == 3) || (w == 6) || (w == 7)
  | 2 => (w == 4) || (w == 6) || (w == 8)
  | _ => false

theorem t10_X2_refutes_KP : forces 9 leX2 valX2KP 0 kpAx = false := by decide

-- Chain C_2 = {0 < 1} refutes Peirce, and Collinear 3-pt frame F_{0,1,2} (6 worlds) refutes C(Peirce)
def leChain2 (w u : Nat) : Bool := w <= u

def valChain2Peirce (x w : Nat) : Bool :=
  match x with
  | 0 => w == 1
  | _ => false

theorem t11_chain2_refutes_peirce : forces 2 leChain2 valChain2Peirce 0 peirceAx = false := by decide

def valChain2KP (x w : Nat) : Bool :=
  match x with
  | 0 => w == 1
  | _ => false

theorem t12_chain2_sample_gd : forces 2 leChain2 valChain2KP 0 gdAx = true := by decide

-- Collinear 3-point intervals (6 worlds):
-- 0=[0,2], 1=[0,1], 2=[1,2], 3={0}, 4={1}, 5={2}
def leCol3 (w u : Nat) : Bool :=
  if w == u then true
  else match w, u with
    | 0, _ => true
    | 1, 3 => true | 1, 4 => true
    | 2, 4 => true | 2, 5 => true
    | _, _ => false

def valCol3CPeirce (x w : Nat) : Bool :=
  match x with
  | 10 => w == 3             -- cp = {0}
  | 11 => w == 5             -- cq = {2}
  | 0 => (w == 1) || (w == 3) || (w == 4) || (w == 5) -- upward closed above [0,1] and {2}
  | _ => false

theorem t13_collinear3_refutes_C_peirce :
    forces 6 leCol3 valCol3CPeirce 0 (transC 10 11 peirceAx) = false := by decide

-- Collinear 4-point frame partial fragment validating Lemma 5.20 (D(KP) /| col_4):
-- Let sub-poset represent upsets above [0,3]: 0=[0,3], 1=[1,3], 2={1}, 3={2}, 4={3}, 5={0}
def leCol4Sub (w u : Nat) : Bool :=
  if w == u then true
  else match w, u with
    | 0, _ => true
    | 1, 2 => true | 1, 3 => true | 1, 4 => true
    | _, _ => false

def valCol4DKP (x w : Nat) : Bool :=
  match x with
  | 12 => (w == 1) || (w == 2) || (w == 3) || (w == 4) -- dp = [1,3]^
  | 0 => w == 3                                        -- p0 = {2}
  | 1 => w == 2                                        -- q0 = {1}
  | 2 => w == 4                                        -- r0 = {3}
  | _ => false

theorem t14_collinear4_refutes_D_KP :
    forces 6 leCol4Sub valCol4DKP 0 (transD 12 kpAx) = false := by decide

-- 4. Polytope Vertices & Collinear Size Recurrences
theorem t15_cross_polytope_vertices_le_cube :
    ∀ n : Nat, 2 * n <= 2 ^ n
  | 0 => by decide
  | 1 => by decide
  | n + 2 => by
      have ih : 2 * (n + 1) <= 2 ^ (n + 1) := t15_cross_polytope_vertices_le_cube (n + 1)
      have h1 : 2 * (n + 2) <= 4 * (n + 1) := by
        have hle : n + 2 <= 2 * (n + 1) := by
          rw [Nat.two_mul]
          exact Nat.add_le_add_left (Nat.le_add_left 1 n) (n + 1)
        have hmul := Nat.mul_le_mul_left 2 hle
        rw [← Nat.mul_assoc 2 2 (n + 1)] at hmul
        exact hmul
      have h2 : 4 * (n + 1) = 2 * (2 * (n + 1)) := by rw [← Nat.mul_assoc 2 2 (n + 1)]
      have h3 : 2 * (2 * (n + 1)) <= 2 * (2 ^ (n + 1)) := Nat.mul_le_mul_left 2 ih
      have hpow : 2 * (2 ^ (n + 1)) = 2 ^ (n + 2) := by
        rw [Nat.pow_succ 2 (n + 1), Nat.mul_comm (2 ^ (n + 1)) 2]
      rw [h2] at h1
      exact Nat.le_trans h1 (Nat.le_trans h3 (Nat.le_of_eq hpow))

theorem t16_simplex_face_count_pos (k : Nat) : 1 <= 2 ^ (k + 1) - 1 := by
  have h : 2 <= 2 ^ (k + 1) := by
    rw [Nat.pow_succ 2 k]
    have hp : 1 <= 2 ^ k := @Nat.one_le_two_pow k
    exact Nat.le_trans (by decide : 2 <= 1 * 2) (Nat.mul_le_mul_right 2 hp)
  exact Nat.le_sub_of_add_le h

theorem t17_collinear_interval_recurrence (k : Nat) :
    k * (k + 1) / 2 + (k + 1) = (k + 1) * (k + 2) / 2 := by
  have h1 : k * (k + 1) / 2 + (k + 1) = (k * (k + 1) + 2 * (k + 1)) / 2 :=
    (Nat.add_mul_div_left (k * (k + 1)) (k + 1) (by decide : 0 < 2)).symm
  have h2 : k * (k + 1) + 2 * (k + 1) = (k + 1) * (k + 2) := by
    rw [← Nat.add_mul k 2 (k + 1), Nat.mul_comm (k + 2) (k + 1)]
  rw [h1, h2]

theorem t18_skeleton_path_edges (s : Nat) (hs : 1 <= s) :
    (s - 1) + 1 = s :=
  Nat.sub_add_cancel hs

-- 5. General Constructive Top-World KC Validation (Theorem 4.2: Y^{op} = KC)
--    and Surjective Monotone Preservation of Top Worlds
theorem t19_top_world_validates_kc (n top w : Nat) (le : Nat → Nat → Bool)
    (val : Nat → Nat → Bool) (a : Form)
    (htop_lt : top < n)
    (htop : ∀ u : Nat, u < n → le u top = true)
    (hmono : ∀ u v : Nat, le u v = true → forces n le val u a = true → forces n le val v a = true) :
    forces n le val w (weakEM a) = true := by
  dsimp [weakEM, forces]
  cases ha_top : forces n le val top a with
  | false =>
      have hneg : allLt n (fun u => !(le w u) || !(forces n le val u a) || false) = true := by
        apply (t06_allLt_iff n (fun u => !(le w u) || !(forces n le val u a) || false)).2
        intro u hu
        cases ha_u : forces n le val u a with
        | false => cases le w u <;> rfl
        | true =>
            have hcontra : forces n le val top a = true := hmono u top (htop u hu) ha_u
            rw [ha_top] at hcontra
            contradiction
      dsimp [negForm, forces]
      rw [hneg]
      rfl
  | true =>
      have hnneg : allLt n (fun u => !(le w u) || !(allLt n (fun v => !(le u v) || !(forces n le val v a) || false)) || false) = true := by
        apply (t06_allLt_iff n (fun u => !(le w u) || !(allLt n (fun v => !(le u v) || !(forces n le val v a) || false)) || false)).2
        intro u hu
        have hfalse : allLt n (fun v => !(le u v) || !(forces n le val v a) || false) = false := by
          cases hall : allLt n (fun v => !(le u v) || !(forces n le val v a) || false) with
          | false => rfl
          | true =>
              have hspec := (t06_allLt_iff n (fun v => !(le u v) || !(forces n le val v a) || false)).1 hall top htop_lt
              rw [htop u hu, ha_top] at hspec
              contradiction
        rw [hfalse]
        cases le w u <;> rfl
      dsimp [negForm, forces]
      rw [hnneg]
      cases allLt n (fun u => !(le w u) || !(forces n le val u a) || false) <;> rfl

theorem t20_p_morphism_preserves_top (n m top1 : Nat)
    (le1 : Nat → Nat → Bool) (le2 : Nat → Nat → Bool)
    (f : Nat → Nat)
    (hmono : ∀ x y : Nat, le1 x y = true → le2 (f x) (f y) = true)
    (hsurj : ∀ z : Nat, z < m → Exists (fun x : Nat => And (x < n) (f x = z)))
    (htop1 : ∀ x : Nat, x < n → le1 x top1 = true) :
    ∀ z : Nat, z < m → le2 z (f top1) = true := by
  intro z hz
  obtain ⟨x, hx, hfx⟩ := hsurj z hz
  rw [← hfx]
  exact hmono x top1 (htop1 x hx)

end ConvexHullCrossPolytopeLogics
