/-
  Information-Geometry Qubit Complexity:
  Exact Scale Invariance, [0, 1] Bounds, Time-Reversal Invariance &
  Exact Rational SO(3) Cayley Basis Invariance

  Original paper: Carlo Cafaro & James Schneeloch (arXiv:2612.02111)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace QubitComplexityInvariance

/-- **Theorem 1 (Exact Positive Scale Invariance & Unit-Interval Bounds):**
    For `C = (vMax - vBar) / vMax` with `0 ≤ vBar ≤ vMax` and `0 < vMax`:
    (1) Scaling `(vBar, vMax) ↦ (k * vBar, k * vMax)` preserves `C` identically.
    (2) `0 ≤ vMax - vBar ≤ vMax`, with `vMax - vBar = 0 ↔ vBar = vMax` and
        `vMax - vBar = vMax ↔ vBar = 0`. -/
theorem complexity_scale_and_bounds (vBar vMax k : Int)
    (h0 : 0 ≤ vBar) (hle : vBar ≤ vMax) :
    ((k * vMax - k * vBar) * vMax = (vMax - vBar) * (k * vMax)) ∧
    (0 ≤ vMax - vBar ∧ vMax - vBar ≤ vMax) ∧
    (vMax - vBar = 0 ↔ vBar = vMax) ∧
    (vMax - vBar = vMax ↔ vBar = 0) := by
  refine ⟨?_, ⟨by omega, by omega⟩, ⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩
  rw [← Int.mul_sub, Int.mul_assoc, Int.mul_comm (vMax - vBar) vMax,
      ← Int.mul_assoc, Int.mul_comm (k * vMax) (vMax - vBar)]

/-- Structural sum of an integer list (zero `Classical.choice`). -/
def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

/-- Structural maximum of a list with initial accumulator (zero `Classical.choice`). -/
def intMax (a b : Int) : Int := if a ≤ b then b else a

def listMaxAcc : Int → List Int → Int
  | m, [] => m
  | m, x :: xs => listMaxAcc (intMax m x) xs

private theorem listSum_append (xs ys : List Int) :
    listSum (xs ++ ys) = listSum xs + listSum ys := by
  induction xs with
  | nil => simp [listSum]
  | cons x xs ih =>
    simp only [List.cons_append, listSum, ih]
    omega

private theorem intMax_comm (a b : Int) : intMax a b = intMax b a := by
  unfold intMax
  by_cases h1 : a ≤ b
  · by_cases h2 : b ≤ a
    · simp [h1, h2]; omega
    · simp [h1, h2]
  · have h2 : b ≤ a := by omega
    simp [h1, h2]

private theorem intMax_assoc (a b c : Int) :
    intMax (intMax a b) c = intMax a (intMax b c) := by
  unfold intMax
  by_cases h1 : a ≤ b <;> by_cases h2 : b ≤ c <;> by_cases h3 : a ≤ c <;> simp_all <;> omega

private theorem listMaxAcc_shift (a b : Int) (xs : List Int) :
    listMaxAcc (intMax a b) xs = intMax a (listMaxAcc b xs) := by
  induction xs generalizing a b with
  | nil => rfl
  | cons x xs ih =>
    simp only [listMaxAcc]
    rw [intMax_assoc, ih a (intMax b x)]

private theorem listMaxAcc_append (m : Int) (xs ys : List Int) :
    listMaxAcc m (xs ++ ys) = listMaxAcc (listMaxAcc m xs) ys := by
  induction xs generalizing m with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append, listMaxAcc]
    exact ih (intMax m x)

/-- **Theorem 2 (Exact Time-Reversal Invariance of Discrete Volume Sum & Peak):**
    For any finite sampled trajectory `vs : List Int`, reversing time leaves both
    `listSum vs` and `listMaxAcc m vs` identically invariant, hence the discrete
    complexity `(n * V_max - ∑ V_i) / (n * V_max)` is time-reversal invariant. -/
theorem time_reversal_invariance (m : Int) (vs : List Int) :
    listSum vs.reverse = listSum vs ∧
    listMaxAcc m vs.reverse = listMaxAcc m vs := by
  constructor
  · induction vs with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.reverse_cons, listSum_append, listSum, ih]
      omega
  · induction vs generalizing m with
    | nil => rfl
    | cons x xs ih =>
      simp only [List.reverse_cons, listMaxAcc_append, listMaxAcc]
      rw [ih m]
      calc intMax (listMaxAcc m xs) x
          = intMax x (listMaxAcc m xs) := intMax_comm _ _
        _ = listMaxAcc (intMax x m) xs := (listMaxAcc_shift x m xs).symm
        _ = listMaxAcc (intMax m x) xs := by rw [intMax_comm x m]

/-- Unnormalized rational Cayley `SO(3)` rotation matrix `M(a, b, c)` with scale
    factor `s = 1 + a^2 + b^2 + c^2`, applied to Bloch vector `(x, y, z)`. -/
def cayleyRotX (a b c x y z : Int) : Int :=
  (1 + a * a - b * b - c * c) * x + 2 * (a * b - c) * y + 2 * (a * c + b) * z

def cayleyRotY (a b c x y z : Int) : Int :=
  2 * (a * b + c) * x + (1 - a * a + b * b - c * c) * y + 2 * (b * c - a) * z

def cayleyRotZ (a b c x y z : Int) : Int :=
  2 * (a * c - b) * x + 2 * (b * c + a) * y + (1 - a * a - b * b + c * c) * z

/-- Helper: quaternion-style norm identity for a 3D vector `(x, y, z)` under `M(a,b,c)` via
    the explicit skew-symmetric cross-product formula
    `M(v) = s * v + 2 * (w × v) + 2 * (w × (w × v))` where `w = (a, b, c)` and
    `s = 1 + a^2 + b^2 + c^2`. -/
private theorem cayley_decomp_x (a b c x y z : Int) :
    let ux := b * z - c * y
    let dot := a * x + b * y + c * z
    cayleyRotX a b c x y z = (1 - a * a - b * b - c * c) * x + 2 * (a * dot + ux) := by
  unfold cayleyRotX
  dsimp only
  have h1 : (1 + a * a - b * b - c * c) * x =
      (1 - a * a - b * b - c * c) * x + 2 * (a * (a * x)) := by
    have hmul : a * (a * x) = a * a * x := (Int.mul_assoc a a x).symm
    rw [hmul, Int.sub_mul, Int.sub_mul, Int.add_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul]
    omega
  have h2 : 2 * (a * b - c) * y = 2 * (a * (b * y) - c * y) := by
    rw [Int.mul_assoc, Int.sub_mul, Int.mul_assoc a b y]
  have h3 : 2 * (a * c + b) * z = 2 * (a * (c * z) + b * z) := by
    rw [Int.mul_assoc, Int.add_mul, Int.mul_assoc a c z]
  have h4 : a * (a * x + b * y + c * z) = a * (a * x) + a * (b * y) + a * (c * z) := by
    rw [Int.mul_add, Int.mul_add]
  rw [h1, h2, h3, h4]
  omega

private theorem cayley_decomp_y (a b c x y z : Int) :
    let uy := c * x - a * z
    let dot := a * x + b * y + c * z
    cayleyRotY a b c x y z = (1 - a * a - b * b - c * c) * y + 2 * (b * dot + uy) := by
  unfold cayleyRotY
  dsimp only
  have h1 : (1 - a * a + b * b - c * c) * y =
      (1 - a * a - b * b - c * c) * y + 2 * (b * (b * y)) := by
    have hmul : b * (b * y) = b * b * y := (Int.mul_assoc b b y).symm
    rw [hmul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.add_mul, Int.sub_mul]
    omega
  have h2 : 2 * (a * b + c) * x = 2 * (b * (a * x) + c * x) := by
    rw [Int.mul_assoc, Int.add_mul, Int.mul_comm a b, Int.mul_assoc b a x]
  have h3 : 2 * (b * c - a) * z = 2 * (b * (c * z) - a * z) := by
    rw [Int.mul_assoc, Int.sub_mul, Int.mul_assoc b c z]
  have h4 : b * (a * x + b * y + c * z) = b * (a * x) + b * (b * y) + b * (c * z) := by
    rw [Int.mul_add, Int.mul_add]
  rw [h1, h2, h3, h4]
  omega

private theorem cayley_decomp_z (a b c x y z : Int) :
    let uz := a * y - b * x
    let dot := a * x + b * y + c * z
    cayleyRotZ a b c x y z = (1 - a * a - b * b - c * c) * z + 2 * (c * dot + uz) := by
  unfold cayleyRotZ
  dsimp only
  have h1 : (1 - a * a - b * b + c * c) * z =
      (1 - a * a - b * b - c * c) * z + 2 * (c * (c * z)) := by
    have hmul : c * (c * z) = c * c * z := (Int.mul_assoc c c z).symm
    rw [hmul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.add_mul, Int.sub_mul, Int.sub_mul]
    omega
  have h2 : 2 * (a * c - b) * x = 2 * (c * (a * x) - b * x) := by
    rw [Int.mul_assoc, Int.sub_mul, Int.mul_comm a c, Int.mul_assoc c a x]
  have h3 : 2 * (b * c + a) * y = 2 * (c * (b * y) + a * y) := by
    rw [Int.mul_assoc, Int.add_mul, Int.mul_comm b c, Int.mul_assoc c b y]
  have h4 : c * (a * x + b * y + c * z) = c * (a * x) + c * (b * y) + c * (c * z) := by
    rw [Int.mul_add, Int.mul_add]
  rw [h1, h2, h3, h4]
  omega

/-- Lagrange's 3D cross-product identity:
    `(b z - c y)^2 + (c x - a z)^2 + (a y - b x)^2 + (a x + b y + c z)^2 = (a^2 + b^2 + c^2)(x^2 + y^2 + z^2)`. -/
private theorem lagrange_3d (a b c x y z : Int) :
    (b * z - c * y) * (b * z - c * y) +
    (c * x - a * z) * (c * x - a * z) +
    (a * y - b * x) * (a * y - b * x) +
    (a * x + b * y + c * z) * (a * x + b * y + c * z) =
    (a * a + b * b + c * c) * (x * x + y * y + z * z) := by
  have sq_sub : ∀ u v : Int, (u - v) * (u - v) = u * u - 2 * (u * v) + v * v := by
    intro u v
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
    omega
  have sq_add3 : ∀ u v w : Int,
      (u + v + w) * (u + v + w) =
      u * u + v * v + w * w + 2 * (u * v) + 2 * (u * w) + 2 * (v * w) := by
    intro u v w
    rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
        Int.mul_add, Int.mul_add, Int.mul_comm v u, Int.mul_comm w u, Int.mul_comm w v]
    omega
  have prod_sq : ∀ p q : Int, (p * q) * (p * q) = p * p * (q * q) := by
    intro p q
    rw [Int.mul_assoc, ← Int.mul_assoc q p q, Int.mul_comm q p,
        Int.mul_assoc p q q, ← Int.mul_assoc]
  have cross_eq : ∀ p q r s : Int, (p * q) * (r * s) = (p * s) * (r * q) := by
    intro p q r s
    calc (p * q) * (r * s)
        = p * (q * (r * s)) := Int.mul_assoc p q (r * s)
      _ = p * (r * (q * s)) := by rw [← Int.mul_assoc q r s, Int.mul_comm q r, Int.mul_assoc r q s]
      _ = p * (r * (s * q)) := by rw [Int.mul_comm q s]
      _ = p * (s * (r * q)) := by rw [← Int.mul_assoc r s q, Int.mul_comm r s, Int.mul_assoc s r q]
      _ = (p * s) * (r * q) := (Int.mul_assoc p s (r * q)).symm
  rw [sq_sub (b * z) (c * y), sq_sub (c * x) (a * z), sq_sub (a * y) (b * x),
      sq_add3 (a * x) (b * y) (c * z),
      prod_sq b z, prod_sq c y, prod_sq c x, prod_sq a z, prod_sq a y, prod_sq b x,
      prod_sq a x, prod_sq b y, prod_sq c z]
  have c1 : (b * z) * (c * y) = (b * y) * (c * z) := cross_eq b z c y
  have c2 : (c * x) * (a * z) = (a * x) * (c * z) := by
    rw [cross_eq c x a z, Int.mul_comm c z, Int.mul_comm a x]
    exact Int.mul_comm (z * c) (x * a)
  have c3 : (a * y) * (b * x) = (a * x) * (b * y) := cross_eq a y b x
  rw [c1, c2, c3]
  rw [Int.add_mul, Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add, Int.mul_add,
      Int.mul_add, Int.mul_add]
  omega

/-- Orthogonality `(w × v) · w = 0` and `(w × v) · v = 0`. -/
private theorem cross_ortho (a b c x y z : Int) :
    a * (b * z - c * y) + b * (c * x - a * z) + c * (a * y - b * x) = 0 ∧
    x * (b * z - c * y) + y * (c * x - a * z) + z * (a * y - b * x) = 0 := by
  have t1 : a * (b * z - c * y) = a * b * z - a * c * y := by
    rw [Int.mul_sub, ← Int.mul_assoc, ← Int.mul_assoc]
  have t2 : b * (c * x - a * z) = b * c * x - a * b * z := by
    rw [Int.mul_sub, ← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm b a]
  have t3 : c * (a * y - b * x) = a * c * y - b * c * x := by
    rw [Int.mul_sub, ← Int.mul_assoc, ← Int.mul_assoc, Int.mul_comm c a, Int.mul_comm c b]
  have s1 : x * (b * z - c * y) = b * (x * z) - c * (x * y) := by
    rw [Int.mul_sub]
    have p1 : x * (b * z) = b * (x * z) := by
      rw [← Int.mul_assoc, Int.mul_comm x b, Int.mul_assoc]
    have p2 : x * (c * y) = c * (x * y) := by
      rw [← Int.mul_assoc, Int.mul_comm x c, Int.mul_assoc]
    rw [p1, p2]
  have s2 : y * (c * x - a * z) = c * (x * y) - a * (y * z) := by
    rw [Int.mul_sub]
    have p1 : y * (c * x) = c * (x * y) := by
      rw [← Int.mul_assoc, Int.mul_comm y c, Int.mul_assoc, Int.mul_comm y x]
    have p2 : y * (a * z) = a * (y * z) := by
      rw [← Int.mul_assoc, Int.mul_comm y a, Int.mul_assoc]
    rw [p1, p2]
  have s3 : z * (a * y - b * x) = a * (y * z) - b * (x * z) := by
    rw [Int.mul_sub]
    have p1 : z * (a * y) = a * (y * z) := by
      rw [← Int.mul_assoc, Int.mul_comm z a, Int.mul_assoc, Int.mul_comm z y]
    have p2 : z * (b * x) = b * (x * z) := by
      rw [← Int.mul_assoc, Int.mul_comm z b, Int.mul_assoc, Int.mul_comm z x]
    rw [p1, p2]
  constructor
  · rw [t1, t2, t3]; omega
  · rw [s1, s2, s3]; omega

/-- **Theorem 3 (Exact Rational `SO(3)` Basis Invariance of Bloch Norm):**
    For any Cayley rotation parameters `(a, b, c) ∈ ℤ^3` with denominator
    `s = 1 + a^2 + b^2 + c^2`, the rotated Bloch vector `M(a,b,c)(x,y,z)` satisfies
    `rx^2 + ry^2 + rz^2 = s^2 * (x^2 + y^2 + z^2)`. -/
theorem cayley_so3_norm_invariance (a b c x y z : Int) :
    let rx := cayleyRotX a b c x y z
    let ry := cayleyRotY a b c x y z
    let rz := cayleyRotZ a b c x y z
    let s := 1 + a * a + b * b + c * c
    rx * rx + ry * ry + rz * rz = s * s * (x * x + y * y + z * z) := by
  dsimp only
  rw [cayley_decomp_x, cayley_decomp_y, cayley_decomp_z]
  let W := a * a + b * b + c * c
  let V := x * x + y * y + z * z
  let k := 1 - a * a - b * b - c * c
  let dot := a * x + b * y + c * z
  let ux := b * z - c * y
  let uy := c * x - a * z
  let uz := a * y - b * x
  have hk : k = 1 - W := by dsimp only [k, W]; omega
  have hs : 1 + a * a + b * b + c * c = 1 + W := by dsimp only [W]; omega
  have hlag : ux * ux + uy * uy + uz * uz + dot * dot = W * V := lagrange_3d a b c x y z
  have hortho := cross_ortho a b c x y z
  have hdot_w : a * ux + b * uy + c * uz = 0 := hortho.1
  have hdot_v : x * ux + y * uy + z * uz = 0 := hortho.2
  have expand_sq : ∀ p q : Int, (k * p + 2 * q) * (k * p + 2 * q) =
      k * k * (p * p) + 4 * k * (p * q) + 4 * (q * q) := by
    intro p q
    rw [Int.add_mul, Int.mul_add, Int.mul_add]
    have h1 : (k * p) * (k * p) = k * k * (p * p) := by
      rw [Int.mul_assoc, ← Int.mul_assoc p k p, Int.mul_comm p k,
          Int.mul_assoc k p p, ← Int.mul_assoc]
    have h2 : (2 * q) * (k * p) = (k * p) * (2 * q) := Int.mul_comm _ _
    have h3 : (k * p) * (2 * q) = 2 * k * (p * q) := by
      rw [Int.mul_assoc k p (2 * q), ← Int.mul_assoc p 2 q, Int.mul_comm p 2,
          Int.mul_assoc 2 p q, ← Int.mul_assoc k 2 (p * q), Int.mul_comm k 2]
    have h4 : (2 * q) * (2 * q) = 4 * (q * q) := by
      rw [Int.mul_assoc, ← Int.mul_assoc q 2 q, Int.mul_comm q 2,
          Int.mul_assoc 2 q q, ← Int.mul_assoc]
      rfl
    have h5 : 2 * k * (p * q) + 2 * k * (p * q) = 4 * k * (p * q) := by
      rw [← Int.add_mul]
      have h24 : 2 * k + 2 * k = 4 * k := by omega
      rw [h24]
    rw [h1, h2, h3, h4]
    omega
  rw [hs]
  change (k * x + 2 * (a * dot + ux)) * (k * x + 2 * (a * dot + ux)) +
         (k * y + 2 * (b * dot + uy)) * (k * y + 2 * (b * dot + uy)) +
         (k * z + 2 * (c * dot + uz)) * (k * z + 2 * (c * dot + uz)) =
         (1 + W) * (1 + W) * V
  rw [expand_sq x (a * dot + ux), expand_sq y (b * dot + uy), expand_sq z (c * dot + uz)]
  have hsum_v : x * (a * dot + ux) + y * (b * dot + uy) + z * (c * dot + uz) = dot * dot := by
    have hmul_add : ∀ p q r : Int, p * (q * dot + r) = (p * q) * dot + p * r := by
      intro p q r
      rw [Int.mul_add, ← Int.mul_assoc]
    rw [hmul_add x a ux, hmul_add y b uy, hmul_add z c uz,
        Int.mul_comm x a, Int.mul_comm y b, Int.mul_comm z c]
    have hd : a * x * dot + b * y * dot + c * z * dot = dot * dot := by
      rw [← Int.add_mul, ← Int.add_mul]
    omega
  have hsum_q :
      (a * dot + ux) * (a * dot + ux) +
      (b * dot + uy) * (b * dot + uy) +
      (c * dot + uz) * (c * dot + uz) = W * (dot * dot) + (ux * ux + uy * uy + uz * uz) := by
    have sq_ad : ∀ t u d : Int,
        (t * d + u) * (t * d + u) =
        (t * t) * (d * d) + 2 * d * (t * u) + u * u := by
      intro t u d
      rw [Int.add_mul, Int.mul_add, Int.mul_add]
      have p1 : (t * d) * (t * d) = t * t * (d * d) := by
        rw [Int.mul_assoc, ← Int.mul_assoc d t d, Int.mul_comm d t,
            Int.mul_assoc t d d, ← Int.mul_assoc]
      have p2 : u * (t * d) = (t * d) * u := Int.mul_comm _ _
      have p3 : (t * d) * u = d * (t * u) := by
        rw [Int.mul_comm t d, Int.mul_assoc]
      have p4 : d * (t * u) + d * (t * u) = 2 * d * (t * u) := by
        rw [← Int.add_mul]
        have h2d : d + d = 2 * d := by omega
        rw [h2d]
      rw [p1, p2, p3]
      omega
    rw [sq_ad a ux dot, sq_ad b uy dot, sq_ad c uz dot]
    have hW : a * a * (dot * dot) + b * b * (dot * dot) + c * c * (dot * dot) = W * (dot * dot) := by
      rw [← Int.add_mul, ← Int.add_mul]
    have h0 : 2 * dot * (a * ux) + 2 * dot * (b * uy) + 2 * dot * (c * uz) = 0 := by
      rw [← Int.mul_add, ← Int.mul_add, hdot_w, Int.mul_zero]
    omega
  have hcomb1 :
      k * k * (x * x) + k * k * (y * y) + k * k * (z * z) = k * k * V := by
    rw [← Int.mul_add, ← Int.mul_add]
  have hcomb2 :
      4 * k * (x * (a * dot + ux)) + 4 * k * (y * (b * dot + uy)) +
      4 * k * (z * (c * dot + uz)) = 4 * k * (dot * dot) := by
    rw [← Int.mul_add, ← Int.mul_add, hsum_v]
  have hcomb3 :
      4 * ((a * dot + ux) * (a * dot + ux)) +
      4 * ((b * dot + uy) * (b * dot + uy)) +
      4 * ((c * dot + uz) * (c * dot + uz)) =
      4 * (W * (dot * dot) + (ux * ux + uy * uy + uz * uz)) := by
    rw [← Int.mul_add, ← Int.mul_add, hsum_q]
  have hfinal :
      k * k * V + 4 * k * (dot * dot) + 4 * (W * (dot * dot) + (ux * ux + uy * uy + uz * uz)) =
      (1 + W) * (1 + W) * V := by
    have huu : ux * ux + uy * uy + uz * uz = W * V - dot * dot := by omega
    rw [huu, hk]
    have hpoly : ∀ w v d : Int,
        (1 - w) * (1 - w) * v + 4 * (1 - w) * d + 4 * (w * d + (w * v - d)) =
        (1 + w) * (1 + w) * v := by
      intro w v d
      have e1 : (1 - w) * (1 - w) = 1 - 2 * w + w * w := by
        rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]; omega
      have e2 : (1 + w) * (1 + w) = 1 + 2 * w + w * w := by
        rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.one_mul, Int.mul_one]; omega
      have e3 : 4 * (1 - w) * d = 4 * d - 4 * (w * d) := by
        rw [Int.mul_sub, Int.sub_mul, Int.mul_one, Int.mul_assoc 4 w d]
      have e4 : 4 * (w * d + (w * v - d)) = 4 * (w * d) + 4 * (w * v) - 4 * d := by omega
      have e5 : (1 - 2 * w + w * w) * v = v - 2 * (w * v) + w * w * v := by
        rw [Int.add_mul, Int.sub_mul, Int.one_mul, Int.mul_assoc 2 w v]
      have e6 : (1 + 2 * w + w * w) * v = v + 2 * (w * v) + w * w * v := by
        rw [Int.add_mul, Int.add_mul, Int.one_mul, Int.mul_assoc 2 w v]
      rw [e1, e2, e3, e4, e5, e6]
      omega
    exact hpoly W V (dot * dot)
  omega

#print axioms complexity_scale_and_bounds
#print axioms time_reversal_invariance
#print axioms cayley_so3_norm_invariance

end QubitComplexityInvariance
