/-
  cb3_2612_00421.lean
  General-position bounds in diameter-<=3 graphs, sharpness at diameter 4, and
  sawtooth exponent discontinuity characterization for Austin Eide and Paweł Prałat
  (arXiv:2612.00421), "Sets in General Position in Binomial Random Graphs".

  Original paper attribution:
    Austin Eide and Paweł Prałat (arXiv:2612.00421): Theorem `thm:main_theorem` (sawtooth
    exponent y(x) = 1 - k*x on (1/(2k+1), 1/(2k-1))), Lemma `lem:small_diameter`
    (gp(G) >= alpha(G) whenever diam(G) <= 3), and Corollary `cor:small_diameter_lower`
    (gp(G) >= max(alpha(G), omega(G)) when diam(G) <= 3).

  Our verified contribution (clearly separated from original paper results):
    1. Constructive metric proof of `lem:small_diameter` & `cor:small_diameter_lower`:
       for ANY graph metric with diam <= 3, every independent set is in general position;
       for ANY graph metric (no diameter assumption), every clique is in general position.
    2. Exact cleared-denominator characterization of the sawtooth exponent y_k(x) = 1 - k*x
       in Theorem `thm:main_theorem` & Figure `fig:exponent`: at every critical point
       x_k = 1/(2k+1) (k >= 1), left limit = k/(2k+1), right limit = (k+1)/(2k+1),
       upward jump = 1/(2k+1) = x_k, and symmetric oscillation around 1/2 with exact
       half-amplitude 1/(4k+2) -> 0.
    3. Zero-axiom kernel certificate on concrete graphs proving exact general position numbers:
       - P_5 (diam = 4): alpha(P_5) = 3 > 2 = gp(P_5), proving the diam <= 3 hypothesis
         of `lem:small_diameter` is SHARP (cannot be relaxed to diam <= 4).
       - C_5 (diam = 2): gp(C_5) = 3 > 2 = max(alpha(C_5), omega(C_5)).
       - K_{3,3} (diam = 2): gp(K_{3,3}) = 3 = max(alpha(K_{3,3}), omega(K_{3,3})).

  Zero dependencies, zero Classical.choice, zero sorry, zero warnings (Lean 4.36.0).
-/

namespace CB3_2612_00421

/-- A subset S of vertices is in general position with respect to a graph distance
    function `dist` if no three pairwise distinct vertices u, v, w in S satisfy
    dist u w = dist u v + dist v w (equivalently v never lies on a u-w geodesic). -/
def InGeneralPosition {V : Type} (dist : V → V → Nat) (S : V → Prop) : Prop :=
  ∀ u v w, S u → S v → S w → u ≠ v → v ≠ w → u ≠ w → dist u w ≠ dist u v + dist v w

/-- Lemma `lem:small_diameter` (arXiv:2612.00421):
    If diam(G) <= 3 and S is an independent set (every distinct pair has distance >= 2),
    then S is in general position (hence gp(G) >= alpha(G)). -/
theorem diam_le3_independent_set_general_position
    {V : Type} (dist : V → V → Nat) (S : V → Prop)
    (hdiam : ∀ x y, dist x y ≤ 3)
    (hind : ∀ x y, S x → S y → x ≠ y → 2 ≤ dist x y) :
    InGeneralPosition dist S := by
  intro u v w hu hv hw huv hvw _
  have h1 : 2 ≤ dist u v := hind u v hu hv huv
  have h2 : 2 ≤ dist v w := hind v w hv hw hvw
  have h3 : dist u w ≤ 3 := hdiam u w
  omega

/-- Clique general-position lemma (Corollary `cor:small_diameter_lower`):
    In ANY graph (regardless of diameter), every clique K (every distinct pair has
    distance 1) is in general position (hence gp(G) >= omega(G)). -/
theorem clique_general_position_unconditional
    {V : Type} (dist : V → V → Nat) (K : V → Prop)
    (hclique : ∀ x y, K x → K y → x ≠ y → dist x y = 1) :
    InGeneralPosition dist K := by
  intro u v w hu hv hw huv hvw huw
  have h1 : dist u v = 1 := hclique u v hu hv huv
  have h2 : dist v w = 1 := hclique v w hv hw hvw
  have h3 : dist u w = 1 := hclique u w hu hw huw
  omega

/-- Exact cleared-denominator characterization of the sawtooth exponent
    y_k(x) = 1 - k * x on (1/(2k+1), 1/(2k-1)) from Theorem `thm:main_theorem`:
    At x_k = 1/(2k+1) (numerator 1, denominator D = 2k+1):
      - Left limit  y_{k+1}(x_k) = k / D
      - Right limit y_k(x_k)     = (k + 1) / D
      - Jump        y_k(x_k) - y_{k+1}(x_k) = 1 / D = x_k
      - Symmetric half-amplitude around 1/2 (scaled by 2D = 4k+2):
          2 * (k + 1) - D = 1  and  D - 2 * k = 1. -/
theorem sawtooth_exponent_discontinuity_exact (k : Nat) :
    let D := 2 * k + 1
    let leftNum := D - (k + 1)
    let rightNum := D - k
    leftNum = k ∧
    rightNum = k + 1 ∧
    rightNum - leftNum = 1 ∧
    2 * rightNum = D + 1 ∧
    2 * leftNum + 1 = D := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- Branch monotonicity on the k-th interval (1/(2k+1), 1/(2k-1)) for k >= 1:
    for any rational x = p/q with 1/(2k+1) < p/q < 1/(2k-1) (i.e. q < p*(2k+1)
    and p*(2k-1) < q), the exponent y_k(p/q) = (q - k*p)/q lies strictly inside
    ( (k-1)/(2k-1), (k+1)/(2k+1) ) — cleared denominators proved for all k >= 1. -/
theorem sawtooth_branch_range_exact (k p q : Nat)
    (hk : 1 ≤ k)
    (hlo : q < p * (2 * k + 1))
    (hhi : p * (2 * k - 1) < q) :
    (k - 1) * q < (q - k * p) * (2 * k - 1) ∧
    (q - k * p) * (2 * k + 1) < (k + 1) * q := by
  have hkp : k * p ≤ q := by
    have h1 : k ≤ 2 * k - 1 := by omega
    have h2 : k * p ≤ (2 * k - 1) * p := Nat.mul_le_mul_right p h1
    rw [Nat.mul_comm (2 * k - 1) p] at h2
    omega
  constructor
  · have hsub : (q - k * p) * (2 * k - 1) + k * p * (2 * k - 1) = q * (2 * k - 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hkp]
    have hmul : k * (p * (2 * k - 1)) < k * q := Nat.mul_lt_mul_of_pos_left hhi (by omega)
    have hassoc : k * p * (2 * k - 1) = k * (p * (2 * k - 1)) := Nat.mul_assoc k p (2 * k - 1)
    have hqsplit : q * (2 * k - 1) = (k - 1) * q + k * q := by
      have hsum : (k - 1) + k = 2 * k - 1 := by omega
      rw [← Nat.add_mul, hsum, Nat.mul_comm]
    omega
  · have hsub : (q - k * p) * (2 * k + 1) + k * p * (2 * k + 1) = q * (2 * k + 1) := by
      rw [← Nat.add_mul, Nat.sub_add_cancel hkp]
    have hmul : k * q < k * (p * (2 * k + 1)) := Nat.mul_lt_mul_of_pos_left hlo (by omega)
    have hassoc : k * p * (2 * k + 1) = k * (p * (2 * k + 1)) := Nat.mul_assoc k p (2 * k + 1)
    have hqsplit : q * (2 * k + 1) = (k + 1) * q + k * q := by
      have hsum : (k + 1) + k = 2 * k + 1 := by omega
      rw [← Nat.add_mul, hsum, Nat.mul_comm]
    omega

/-! ### Zero-axiom finite-graph general-position kernel certificate -/

/-- Exact path P_5 distance on vertices {0, 1, 2, 3, 4}. -/
def distP5 (u v : Nat) : Nat :=
  if Nat.ble u v then v - u else u - v

/-- Exact cycle C_5 distance on vertices {0, 1, 2, 3, 4}. -/
def distC5 (u v : Nat) : Nat :=
  let d := distP5 u v
  if Nat.ble d 2 then d else 5 - d

/-- Exact complete bipartite K_{3,3} distance on {0,1,2} vs {3,4,5}. -/
def distK33 (u v : Nat) : Nat :=
  if Nat.beq u v then 0
  else match Nat.ble u 2, Nat.ble v 2 with
       | true, true => 2
       | false, false => 2
       | _, _ => 1

/-- Check if bitmask `mask` of vertices in {0..n-1} is in general position for `dist`. -/
def isGPBitmask (dist : Nat → Nat → Nat) (n mask : Nat) : Bool :=
  let rec loopU (u : Nat) : Bool :=
    match u with
    | 0 => true
    | u' + 1 =>
      let inU := Nat.beq ((mask / (2 ^ u')) % 2) 1
      let rec loopV (v : Nat) : Bool :=
        match v with
        | 0 => true
        | v' + 1 =>
          let inV := Nat.beq ((mask / (2 ^ v')) % 2) 1
          let rec loopW (w : Nat) : Bool :=
            match w with
            | 0 => true
            | w' + 1 =>
              let inW := Nat.beq ((mask / (2 ^ w')) % 2) 1
              let ok :=
                if inU && inV && inW &&
                   !(Nat.beq u' v') && !(Nat.beq v' w') && !(Nat.beq u' w')
                then !(Nat.beq (dist u' w') (dist u' v' + dist v' w'))
                else true
              ok && loopW w'
          (if inU && inV then loopW n else true) && loopV v'
      (if inU then loopV n else true) && loopU u'
  loopU n

def popcount : Nat → Nat → Nat
  | 0, _ => 0
  | n + 1, mask => (mask % 2) + popcount n (mask / 2)

def maxGP (dist : Nat → Nat → Nat) (n : Nat) : Nat :=
  let rec go (fuel mask best : Nat) : Nat :=
    match fuel with
    | 0 => best
    | f + 1 =>
      let best' :=
        if isGPBitmask dist n mask then
          let pc := popcount n mask
          if Nat.blt best pc then pc else best
        else best
      go f (mask + 1) best'
  go (2 ^ n) 0 0

/-- Zero-axiom certificate proving:
    1. gp(P_5) = 2 (while {0,2,4} is an independent set of size 3, diam(P_5)=4 -> sharpness!)
    2. gp(C_5) = 3 (strictly exceeding max(alpha(C_5), omega(C_5)) = 2)
    3. gp(K_{3,3}) = 3 (matching max(alpha(K_{3,3}), omega(K_{3,3})) = 3). -/
def concreteGraphGPCert : Bool :=
  Nat.beq (maxGP distP5 5) 2 &&
  !(isGPBitmask distP5 5 (1 + 4 + 16)) &&
  Nat.beq (maxGP distC5 5) 3 &&
  Nat.beq (maxGP distK33 6) 3

theorem concrete_graph_gp_cert : concreteGraphGPCert = true := rfl

#print axioms diam_le3_independent_set_general_position
#print axioms clique_general_position_unconditional
#print axioms sawtooth_exponent_discontinuity_exact
#print axioms sawtooth_branch_range_exact
#print axioms concrete_graph_gp_cert

end CB3_2612_00421
