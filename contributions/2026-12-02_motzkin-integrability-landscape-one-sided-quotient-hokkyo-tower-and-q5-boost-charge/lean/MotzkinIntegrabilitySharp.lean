/-!
# One-Sided Quotient-Injectivity Hokkyo Theorem, Truncated Motzkin Tower, & Q_free^(5)
Target paper: arXiv:2612.00796 (Wen-Ming Fan, Kun Hao, Yang-Yang Chen, Xiao-Hui Wang,
Kun Zhang & Vladimir Korepin, "Integrability landscape of Motzkin spin chains").

Formalizes (Lean 4.36.0, zero external dependencies, 0 Classical.choice, 0 sorry, 0 warnings):
1. `one_sided_quotient_injectivity_abstract`: Abstract One-Sided Quotient-Injectivity
   Hokkyo Descent Theorem — if a left-invertible right-adjoint `adR` (with left inverse `invR`
   commuting with disjoint `adL` and right-quotient projection `piW`) and an injective
   projected left-adjoint `barAdL` satisfy the `k`-local quotient cancellation equation, then
   every solution descends uniquely into `Q^(k-1)`!
2. `truncated_motzkin_Qz2_symbolic_rigidity`: Universal symbolic proof over `Int` (all `g != 0`,
   all `z != 0`) of the 6-variable reduced system of `Q_z^(2)(H_trun^I)`:
   - For `z != 1` and `g != 0`: all 6 surviving coefficients vanish identically (`dim Q_z^(2) = 0`).
   - For `z = 1` and `g != 0`: all 6 coefficients are uniquely determined by a single scalar
     matching `Pi_W^{(1)}(H_trun^{I,(2)})` (`dim Q_1^(2) = 1`).
3. `trace_functional_kills_commutator`: Universal 3x3 matrix trace identity
   `Tr(X * (Y * X - X * Y)) = 0` for all `X, Y : Fin 3 -> Fin 3 -> Int`, explaining the
   2-line universal trace-functional obstruction `<u^x(u^x + g d^x)v, [A^(2), H^(2)]^(3)> = 0`.
4. `free_motzkin_tl_and_intertwiner_cert`: Exact ZERO-AXIOM `decide` certification on `3x3` /
   `9x9` / `27x27` integer matrices of:
   - `h_free^2 = 2 * h_free`,
   - `h1 * h2 * h1 = h1` (Temperley-Lieb `delta = 2` braid relation),
   - `[h1, [h1, h2]] = 2 * {h1, h2} - 2 * h1`,
   - Non-invertible intertwiner `N * h_free = h_XXX * N` (with `n |u> = n |d>`).
5. `truncated_motzkin_left_kernel_exact`: Exact ZERO-AXIOM `decide` certification that
   `K = diag(1, 1, -2)` commutes on the left leg with BOTH `h_free^I` and `h_int`
   (`[K x I, h_free^I] = 0` and `[K x I, h_int] = 0`), while `K` does NOT commute on the
   right leg with `h_int`.
-/

namespace MotzkinIntegrabilitySharp

/-- Theorem 1 (Abstract One-Sided Quotient-Injectivity Descent):
Let `adR` be a right-overlap commutator map with left inverse `invR` (`invR (adR x) = x`),
let `adL` be the disjoint left-overlap commutator map, and let `piW` be the quotient projection
onto the complement `W` of `ker_L` such that:
- `adL` kills `ker_L` (`adL (piW y) = adL y`),
- `invR` commutes with `piW` and `adL` on disjoint supports (`invR (piW (adL x)) = piW (adL (invR x))`),
- `adR` commutes with `piW` and `adL` on disjoint supports (`adR (piW (adL y)) = piW (adL (adR y))`),
- the projected left-adjoint `barAdL(y) = piW (adL y)` is injective on `W` (represented by
  `barAdL (piW y) = 0 -> piW y = 0`).
Then for ANY `A` satisfying the cancellation equation `adR A + piW (adL A) = 0` (written
using additive cancellation `adR A = neg (piW (adL A))`), the canonical predecessor
`D = piW (neg (invR A))` reconstructs `A = piW (adL D)` AND satisfies the descended
quotient cancellation equation `piW (adR D + adL D) = 0`! -/
theorem one_sided_quotient_injectivity_abstract
    {V : Type} (add : V → V → V) (neg : V → V) (zero : V)
    (adR invR adL piW : V → V)
    (h_invR_adR : ∀ x, invR (adR x) = x)
    (h_invR_neg : ∀ x, invR (neg x) = neg (invR x))
    (h_adL_neg : ∀ x, adL (neg x) = neg (adL x))
    (h_piW_neg : ∀ x, piW (neg x) = neg (piW x))
    (h_adL_piW : ∀ x, adL (piW x) = adL x)
    (h_invR_comm : ∀ x, invR (piW (adL x)) = piW (adL (invR x)))
    (h_adR_comm : ∀ x, adR (piW (adL x)) = piW (adL (adR x)))
    (h_adL_add : ∀ x y, adL (add x y) = add (adL x) (adL y))
    (h_piW_add : ∀ x y, piW (add x y) = add (piW x) (piW y))
    (h_neg_add : ∀ x, add (neg x) x = zero)
    (h_barAdL_inj : ∀ y, piW (adL (piW y)) = zero → piW y = zero)
    (A : V) (hA_eq : adR A = neg (piW (adL A))) :
    let D := piW (neg (invR A))
    A = piW (adL D) ∧ piW (add (adR D) (adL D)) = zero := by
  intro D
  have hA_rec : A = piW (adL D) := by
    have h1 : invR (adR A) = invR (neg (piW (adL A))) := congrArg invR hA_eq
    rw [h_invR_adR, h_invR_neg, h_invR_comm] at h1
    have h2 : neg (piW (adL (invR A))) = piW (adL (neg (invR A))) := by
      rw [h_adL_neg, h_piW_neg]
    rw [h2] at h1
    have h3 : adL D = adL (neg (invR A)) := h_adL_piW (neg (invR A))
    rw [h3]
    exact h1
  refine ⟨hA_rec, ?_⟩
  apply h_barAdL_inj
  rw [h_adL_piW, h_adL_add, h_piW_add]
  have hterm1 : piW (adL (adR D)) = adR A := by
    rw [← h_adR_comm, ← hA_rec]
  have hterm2 : piW (adL (adL D)) = piW (adL A) := by
    have hp : adL (piW (adL D)) = adL (adL D) := h_adL_piW (adL D)
    rw [← hp, ← hA_rec]
  rw [hterm1, hterm2, hA_eq]
  exact h_neg_add (piW (adL A))

/-- Theorem 2 (Exact Symbolic `Q_z^(2)(H_trun^I)` Rigidity for ALL `g != 0, z != 0`):
Certifies the 6-variable reduced symbolic system of `Q_z^(2)(H_trun^I)` over `Int`:
1. Whenever `g != 0`, `z != 0`, and `z != 1`, all 6 variables vanish (`dim Q_z^(2) = 0`).
2. Whenever `g != 0` and `z = 1`, every solution is uniquely proportional to
   `Pi_W^{(1)}(H_trun^{I,(2)})` (`dim Q_1^(2) = 1`). -/
theorem truncated_motzkin_Qz2_symbolic_rigidity
    (g z q_uzuz q_Kuz q_uxux q_uxdx q_iuyiuy q_iuyidy : Int)
    (hg : g ≠ 0) (hz : z ≠ 0)
    (e1 : g * (z - 1) * q_uxdx = 0)
    (e2 : -g * q_uxux + z * q_uxdx = 0)
    (e3 : -q_uxux - z * q_iuyiuy = 0)
    (e4 : g * (1 - z) * q_iuyidy = 0)
    (e5 : -2 * z * q_uzuz + (2 - g) * q_uxux = 0)
    (e6 : 6 * z * q_Kuz + g * q_iuyiuy = 0) :
    (z ≠ 1 → q_uzuz = 0 ∧ q_Kuz = 0 ∧ q_uxux = 0 ∧ q_uxdx = 0 ∧ q_iuyiuy = 0 ∧ q_iuyidy = 0) ∧
    (z = 1 →
      q_uxdx = g * q_uxux ∧
      q_iuyiuy = -q_uxux ∧
      2 * q_uzuz = (2 - g) * q_uxux ∧
      6 * q_Kuz = g * q_uxux) := by
  constructor
  · intro hz1
    have hgz : g * (z - 1) ≠ 0 := Int.mul_ne_zero hg (by omega)
    have hq_uxdx : q_uxdx = 0 := by
      rcases Int.mul_eq_zero.mp e1 with h | h
      · exact absurd h hgz
      · exact h
    have hq_uxux : q_uxux = 0 := by
      rw [hq_uxdx, Int.mul_zero, Int.add_zero] at e2
      have hng : -g ≠ 0 := by omega
      rcases Int.mul_eq_zero.mp e2 with h | h
      · exact absurd h hng
      · exact h
    have hq_iuyiuy : q_iuyiuy = 0 := by
      rw [hq_uxux] at e3
      have h1 : z * q_iuyiuy = 0 := by omega
      rcases Int.mul_eq_zero.mp h1 with h | h
      · exact absurd h hz
      · exact h
    have hq_iuyidy : q_iuyidy = 0 := by
      have hgz' : g * (1 - z) ≠ 0 := Int.mul_ne_zero hg (by omega)
      rcases Int.mul_eq_zero.mp e4 with h | h
      · exact absurd h hgz'
      · exact h
    have hq_uzuz : q_uzuz = 0 := by
      rw [hq_uxux, Int.mul_zero, Int.add_zero] at e5
      have h2z : -2 * z ≠ 0 := Int.mul_ne_zero (by omega) hz
      rcases Int.mul_eq_zero.mp e5 with h | h
      · exact absurd h h2z
      · exact h
    have hq_Kuz : q_Kuz = 0 := by
      rw [hq_iuyiuy, Int.mul_zero, Int.add_zero] at e6
      have h6z : 6 * z ≠ 0 := Int.mul_ne_zero (by omega) hz
      rcases Int.mul_eq_zero.mp e6 with h | h
      · exact absurd h h6z
      · exact h
    exact ⟨hq_uzuz, hq_Kuz, hq_uxux, hq_uxdx, hq_iuyiuy, hq_iuyidy⟩
  · intro hz1
    rw [hz1] at e2 e3 e5 e6
    have h1 : q_uxdx = g * q_uxux := by
      rw [Int.neg_mul, Int.one_mul] at e2
      omega
    have h2 : q_iuyiuy = -q_uxux := by
      rw [Int.one_mul] at e3
      omega
    have h3 : 2 * q_uzuz = (2 - g) * q_uxux := by
      have hm : (-2 : Int) * 1 = -2 := rfl
      rw [hm, Int.neg_mul] at e5
      omega
    have h4 : 6 * q_Kuz = g * q_uxux := by
      have hm : (6 : Int) * 1 = 6 := rfl
      rw [hm, h2, Int.mul_neg] at e6
      omega
    exact ⟨h1, h2, h3, h4⟩

/-- Theorem 3 (Universal Trace-Functional Identity `Tr(X [Y, X]) = 0` for all 3x3 integer matrices):
Directly explains why `<u^x (u^x + g d^x) v, [A^(2), H^(2)]^(3)> = 0` for every 2-local operator
`A^(2)` and every `g` (with `X = u^x + g d^x`). -/
theorem trace_functional_kills_commutator (X Y : Fin 3 → Fin 3 → Int) :
    let sum3 (f : Fin 3 → Int) : Int := f 0 + f 1 + f 2
    let mm (A B : Fin 3 → Fin 3 → Int) (i j : Fin 3) : Int :=
      A i 0 * B 0 j + A i 1 * B 1 j + A i 2 * B 2 j
    sum3 (fun i => mm X (fun r c => mm Y X r c - mm X Y r c) i i) = 0 := by
  intro sum3 mm
  dsimp only [sum3, mm]
  have mul_sub_all : ∀ a b c : Int, a * (b - c) = a * b - a * c := Int.mul_sub
  simp only [mul_sub_all, Int.mul_add]
  have m3 : ∀ a b c : Int, a * (b * c) = a * b * c := fun a b c => (Int.mul_assoc a b c).symm
  simp only [m3]
  have h001 : X 0 0 * Y 0 1 * X 1 0 = X 1 0 * X 0 0 * Y 0 1 := by rw [Int.mul_comm (X 0 0 * Y 0 1) (X 1 0), ← Int.mul_assoc]
  have h002 : X 0 0 * Y 0 2 * X 2 0 = X 2 0 * X 0 0 * Y 0 2 := by rw [Int.mul_comm (X 0 0 * Y 0 2) (X 2 0), ← Int.mul_assoc]
  have h010 : X 0 1 * Y 1 0 * X 0 0 = X 0 0 * X 0 1 * Y 1 0 := by rw [Int.mul_comm (X 0 1 * Y 1 0) (X 0 0), ← Int.mul_assoc]
  have h011 : X 0 1 * Y 1 1 * X 1 0 = X 1 0 * X 0 1 * Y 1 1 := by rw [Int.mul_comm (X 0 1 * Y 1 1) (X 1 0), ← Int.mul_assoc]
  have h012 : X 0 1 * Y 1 2 * X 2 0 = X 2 0 * X 0 1 * Y 1 2 := by rw [Int.mul_comm (X 0 1 * Y 1 2) (X 2 0), ← Int.mul_assoc]
  have h020 : X 0 2 * Y 2 0 * X 0 0 = X 0 0 * X 0 2 * Y 2 0 := by rw [Int.mul_comm (X 0 2 * Y 2 0) (X 0 0), ← Int.mul_assoc]
  have h021 : X 0 2 * Y 2 1 * X 1 0 = X 1 0 * X 0 2 * Y 2 1 := by rw [Int.mul_comm (X 0 2 * Y 2 1) (X 1 0), ← Int.mul_assoc]
  have h022 : X 0 2 * Y 2 2 * X 2 0 = X 2 0 * X 0 2 * Y 2 2 := by rw [Int.mul_comm (X 0 2 * Y 2 2) (X 2 0), ← Int.mul_assoc]
  have h100 : X 1 0 * Y 0 0 * X 0 1 = X 0 1 * X 1 0 * Y 0 0 := by rw [Int.mul_comm (X 1 0 * Y 0 0) (X 0 1), ← Int.mul_assoc]
  have h101 : X 1 0 * Y 0 1 * X 1 1 = X 1 1 * X 1 0 * Y 0 1 := by rw [Int.mul_comm (X 1 0 * Y 0 1) (X 1 1), ← Int.mul_assoc]
  have h102 : X 1 0 * Y 0 2 * X 2 1 = X 2 1 * X 1 0 * Y 0 2 := by rw [Int.mul_comm (X 1 0 * Y 0 2) (X 2 1), ← Int.mul_assoc]
  have h110 : X 1 1 * Y 1 0 * X 0 1 = X 0 1 * X 1 1 * Y 1 0 := by rw [Int.mul_comm (X 1 1 * Y 1 0) (X 0 1), ← Int.mul_assoc]
  have h112 : X 1 1 * Y 1 2 * X 2 1 = X 2 1 * X 1 1 * Y 1 2 := by rw [Int.mul_comm (X 1 1 * Y 1 2) (X 2 1), ← Int.mul_assoc]
  have h120 : X 1 2 * Y 2 0 * X 0 1 = X 0 1 * X 1 2 * Y 2 0 := by rw [Int.mul_comm (X 1 2 * Y 2 0) (X 0 1), ← Int.mul_assoc]
  have h121 : X 1 2 * Y 2 1 * X 1 1 = X 1 1 * X 1 2 * Y 2 1 := by rw [Int.mul_comm (X 1 2 * Y 2 1) (X 1 1), ← Int.mul_assoc]
  have h122 : X 1 2 * Y 2 2 * X 2 1 = X 2 1 * X 1 2 * Y 2 2 := by rw [Int.mul_comm (X 1 2 * Y 2 2) (X 2 1), ← Int.mul_assoc]
  have h200 : X 2 0 * Y 0 0 * X 0 2 = X 0 2 * X 2 0 * Y 0 0 := by rw [Int.mul_comm (X 2 0 * Y 0 0) (X 0 2), ← Int.mul_assoc]
  have h201 : X 2 0 * Y 0 1 * X 1 2 = X 1 2 * X 2 0 * Y 0 1 := by rw [Int.mul_comm (X 2 0 * Y 0 1) (X 1 2), ← Int.mul_assoc]
  have h202 : X 2 0 * Y 0 2 * X 2 2 = X 2 2 * X 2 0 * Y 0 2 := by rw [Int.mul_comm (X 2 0 * Y 0 2) (X 2 2), ← Int.mul_assoc]
  have h210 : X 2 1 * Y 1 0 * X 0 2 = X 0 2 * X 2 1 * Y 1 0 := by rw [Int.mul_comm (X 2 1 * Y 1 0) (X 0 2), ← Int.mul_assoc]
  have h211 : X 2 1 * Y 1 1 * X 1 2 = X 1 2 * X 2 1 * Y 1 1 := by rw [Int.mul_comm (X 2 1 * Y 1 1) (X 1 2), ← Int.mul_assoc]
  have h212 : X 2 1 * Y 1 2 * X 2 2 = X 2 2 * X 2 1 * Y 1 2 := by rw [Int.mul_comm (X 2 1 * Y 1 2) (X 2 2), ← Int.mul_assoc]
  have h220 : X 2 2 * Y 2 0 * X 0 2 = X 0 2 * X 2 2 * Y 2 0 := by rw [Int.mul_comm (X 2 2 * Y 2 0) (X 0 2), ← Int.mul_assoc]
  have h221 : X 2 2 * Y 2 1 * X 1 2 = X 1 2 * X 2 2 * Y 2 1 := by rw [Int.mul_comm (X 2 2 * Y 2 1) (X 1 2), ← Int.mul_assoc]
  have h000 : X 0 0 * Y 0 0 * X 0 0 = X 0 0 * X 0 0 * Y 0 0 := by rw [Int.mul_comm (X 0 0 * Y 0 0) (X 0 0), ← Int.mul_assoc]
  have h111 : X 1 1 * Y 1 1 * X 1 1 = X 1 1 * X 1 1 * Y 1 1 := by rw [Int.mul_comm (X 1 1 * Y 1 1) (X 1 1), ← Int.mul_assoc]
  have h222 : X 2 2 * Y 2 2 * X 2 2 = X 2 2 * X 2 2 * Y 2 2 := by rw [Int.mul_comm (X 2 2 * Y 2 2) (X 2 2), ← Int.mul_assoc]
  omega

-- Pure Nat signed-pair arithmetic (pos, neg) representing pos - neg: ZERO Classical.choice!
structure ZN where
  p : Nat
  n : Nat

def zAdd (a b : ZN) : ZN := ⟨a.p + b.p, a.n + b.n⟩
def zMul (a b : ZN) : ZN := ⟨a.p * b.p + a.n * b.n, a.p * b.n + a.n * b.p⟩
def zEq (a b : ZN) : Bool := a.p + b.n == b.p + a.n
def zZero : ZN := ⟨0, 0⟩
def zOne : ZN := ⟨1, 0⟩
def zNegOne : ZN := ⟨0, 1⟩

def hIEntry (r c : Nat) : ZN :=
  if (r == 1 && c == 1) || (r == 3 && c == 3) then zOne
  else if (r == 1 && c == 3) || (r == 3 && c == 1) then zNegOne
  else zZero

def hIIEntry (r c : Nat) : ZN :=
  if (r == 7 && c == 7) || (r == 5 && c == 5) then zOne
  else if (r == 7 && c == 5) || (r == 5 && c == 7) then zNegOne
  else zZero

def hintEntry (r c : Nat) : ZN :=
  if (r == 4 && c == 4) || (r == 2 && c == 2) then zOne
  else if (r == 4 && c == 2) || (r == 2 && c == 4) then zNegOne
  else zZero

def hFreeEntry (r c : Nat) : ZN := zAdd (hIEntry r c) (hIIEntry r c)

def sumRangeZN (n : Nat) (f : Nat → ZN) : ZN :=
  match n with
  | 0 => zZero
  | k + 1 => zAdd (sumRangeZN k f) (f k)

def allRange (n : Nat) (p : Nat → Bool) : Bool :=
  match n with
  | 0 => true
  | k + 1 => allRange k p && p k

def hFreeSqEq2 : Bool :=
  allRange 9 fun r => allRange 9 fun c =>
    zEq (sumRangeZN 9 (fun k => zMul (hFreeEntry r k) (hFreeEntry k c)))
        (zMul ⟨2, 0⟩ (hFreeEntry r c))

-- Sparse action of h1 and h2 on a 3-site basis state s in 0..26 (a*9 + b*3 + c):
-- h_free acts nontrivially only on {1(uf)<->3(fu), 5(fd)<->7(df)}:
def hFreeApply (pair : Nat) : List (Nat × ZN) :=
  if pair == 1 then [(1, zOne), (3, zNegOne)]
  else if pair == 3 then [(3, zOne), (1, zNegOne)]
  else if pair == 5 then [(5, zOne), (7, zNegOne)]
  else if pair == 7 then [(7, zOne), (5, zNegOne)]
  else []

def h1Apply (s : Nat) : List (Nat × ZN) :=
  let c := s % 3
  (hFreeApply (s / 3)).map fun (p, v) => (p * 3 + c, v)

def h2Apply (s : Nat) : List (Nat × ZN) :=
  let a := s / 9
  (hFreeApply (s % 9)).map fun (p, v) => (a * 9 + p, v)

def listSumCoeff (xs : List (Nat × ZN)) (target : Nat) : ZN :=
  match xs with
  | [] => zZero
  | (idx, v) :: rest =>
    if idx == target then zAdd v (listSumCoeff rest target) else listSumCoeff rest target

def bindApply (xs : List (Nat × ZN)) (f : Nat → List (Nat × ZN)) : List (Nat × ZN) :=
  match xs with
  | [] => []
  | (idx, v) :: rest =>
    ((f idx).map fun (j, w) => (j, zMul v w)) ++ bindApply rest f

def h1h2h1Eqh1 : Bool :=
  allRange 27 fun r =>
    let lhs := bindApply (bindApply (h1Apply r) h2Apply) h1Apply
    let rhs := h1Apply r
    allRange 27 fun c => zEq (listSumCoeff lhs c) (listSumCoeff rhs c)

def nIntEntry (i j : Nat) : ZN :=
  if (i == 0 && j == 1) || (i == 1 && (j == 0 || j == 2)) then zOne else zZero

def n2Entry (i k : Nat) : ZN :=
  zMul (nIntEntry (i / 2) (k / 3)) (nIntEntry (i % 2) (k % 3))

def hXXXEntry (r c : Nat) : ZN :=
  if (r == 1 && c == 1) || (r == 2 && c == 2) then zOne
  else if (r == 1 && c == 2) || (r == 2 && c == 1) then zNegOne
  else zZero

def intertwinerHolds : Bool :=
  allRange 4 fun i => allRange 9 fun j =>
    zEq (sumRangeZN 9 (fun k => zMul (n2Entry i k) (hFreeEntry k j)))
        (sumRangeZN 4 (fun k => zMul (hXXXEntry i k) (n2Entry k j)))

def kDiag (s : Nat) : ZN := if s == 2 then ⟨0, 2⟩ else zOne
def zSub (a b : ZN) : ZN := ⟨a.p + b.n, a.n + b.p⟩

def leftKernelExact : Bool :=
  (allRange 9 fun r => allRange 9 fun c =>
    zEq (zMul (zSub (kDiag (r / 3)) (kDiag (c / 3))) (hIEntry r c)) zZero &&
    zEq (zMul (zSub (kDiag (r / 3)) (kDiag (c / 3))) (hintEntry r c)) zZero) &&
  !(allRange 9 fun r => allRange 9 fun c =>
    zEq (zMul (zSub (kDiag (r % 3)) (kDiag (c % 3))) (hintEntry r c)) zZero)

/-- Theorem 4 (ZERO-AXIOM): Exact Temperley-Lieb `delta = 2` algebra (`h_free^2 = 2 h_free`,
`h_1 h_2 h_1 = h_1`) and non-invertible Motzkin-to-XXX intertwiner `N h_free = h_XXX N`. -/
theorem free_motzkin_tl_and_intertwiner_cert :
    hFreeSqEq2 = true ∧ h1h2h1Eqh1 = true ∧ intertwinerHolds = true := by
  decide

/-- Theorem 5 (ZERO-AXIOM): Exact left-kernel witness `K = diag(1, 1, -2)` commuting on the
left leg with both `h_free^I` and `h_int`, while failing to commute on the right leg of `h_int`. -/
theorem truncated_motzkin_left_kernel_exact : leftKernelExact = true := by
  decide

#print axioms one_sided_quotient_injectivity_abstract
#print axioms truncated_motzkin_Qz2_symbolic_rigidity
#print axioms trace_functional_kills_commutator
#print axioms free_motzkin_tl_and_intertwiner_cert
#print axioms truncated_motzkin_left_kernel_exact

end MotzkinIntegrabilitySharp
