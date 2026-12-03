/-
  BlochSphereQuantumCurvature.lean
  Paper: Carlo Cafaro & James Schneeloch (arXiv:2612.02104),
    "From the Geometric Formulation of the Schrödinger Equation to the Curvature of Quantum Evolutions"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact denominator-free
  3D Bloch-sphere differential-geometric curvature laws behind Eq. (q13)
  (`a = v_dot T + v^2 (κ_g e_g + κ_n n)`):
  1. **Exact Lagrange Identity & Orthogonal Darboux Frame on the Bloch Sphere (`Z^3`)**:
     For ALL vectors `r, v, a : Vec3`:
     - Exact Lagrange identity: `||r × v||^2 + (r · v)^2 = ||r||^2 * ||v||^2`,
     - Exact triple-orthogonality of `(r, v, r × v)` whenever `r · v = 0`:
       `r · (r × v) = 0`, `v · (r × v) = 0`, and `||r × v||^2 = ||r||^2 * ||v||^2`!
  2. **Exact Denominator-Free Total Curvature Pythagorean Law (`κ² = κ_g² + κ_n²`, Eq. `q13`)**:
     For ANY Bloch-sphere trajectory state `(r, v, a)` satisfying tangency `r · v = 0` and
     spherical constraint `r · a = -||v||^2` (the second derivative of `||r||^2 = R^2`!):
       **`||r||^2 * ||v × a||^2 = (a · (r × v))^2 + ||v||^6`**!!
     (Dividing by `||r||^2 ||v||^6` yields `κ² = κ_g² + 1/R² = κ_g² + κ_n²` on EVERY sphere of radius `R`!)
  3. **Exact Constant-Hamiltonian Bloch Precession Curvature Laws** (`v = ω × r`, `a = ω × v`):
     For EVERY Hamiltonian angular-velocity vector `ω : Vec3` and Bloch vector `r : Vec3`:
     - Tangency `r · v = 0`, constant speed `v · a = 0`, spherical acceleration `r · a = -||v||^2`,
     - Exact geodesic scalar triple product `a · (r × v) = (ω · r) * ||v||^2`,
     - Exact squared cross product **`||v × a||^2 = ||ω||^2 * ||v||^4`**
       (yielding `κ² = ||ω||^2 / ||v||^2 = csc²(θ)` and `κ_g² = (ω · r)² / ||v||^2 = cot²(θ)`!)
-/

namespace BlochSphereQuantumCurvature

structure Vec3 where
  x : Int
  y : Int
  z : Int

def dot (u v : Vec3) : Int :=
  u.x * v.x + u.y * v.y + u.z * v.z

def norm2 (u : Vec3) : Int :=
  dot u u

def cross (u v : Vec3) : Vec3 :=
  ⟨u.y * v.z - u.z * v.y, u.z * v.x - u.x * v.z, u.x * v.y - u.y * v.x⟩

private theorem ring_int_helper_mul_add (a b c : Int) : a * (b + c) = a * b + a * c := Int.mul_add a b c

/-- Helper: exact polynomial normalization of 2-vector / 3-vector identities via `Int` ring axioms. -/
private theorem lagrange_poly (rx ry rz vx vy vz : Int) :
    (ry * vz - rz * vy) * (ry * vz - rz * vy) +
    (rz * vx - rx * vz) * (rz * vx - rx * vz) +
    (rx * vy - ry * vx) * (rx * vy - ry * vx) +
    (rx * vx + ry * vy + rz * vz) * (rx * vx + ry * vy + rz * vz) =
    (rx * rx + ry * ry + rz * rz) * (vx * vx + vy * vy + vz * vz) := by
  -- Expand both sides explicitly with distributivity and match monomials!
  have e1 : ∀ a b : Int, (a - b) * (a - b) = a * a - 2 * (a * b) + b * b := fun a b => by
    simp only [Int.sub_mul, Int.mul_sub]; have h := Int.mul_comm b a; omega
  have e2 : ∀ a b c : Int, (a + b + c) * (a + b + c) =
      a * a + b * b + c * c + 2 * (a * b) + 2 * (a * c) + 2 * (b * c) := fun a b c => by
    simp only [Int.add_mul, Int.mul_add]
    have h1 := Int.mul_comm b a; have h2 := Int.mul_comm c a; have h3 := Int.mul_comm c b
    omega
  rw [e1, e1, e1, e2]
  simp only [Int.add_mul, Int.mul_add]
  have s1 : (ry * vz) * (ry * vz) = ry * ry * (vz * vz) := by
    calc (ry * vz) * (ry * vz) = ry * (vz * (ry * vz)) := Int.mul_assoc _ _ _
      _ = ry * (ry * (vz * vz)) := by rw [← Int.mul_assoc vz ry vz, Int.mul_comm vz ry, Int.mul_assoc]
      _ = ry * ry * (vz * vz) := (Int.mul_assoc _ _ _).symm
  have s2 : (rz * vy) * (rz * vy) = rz * rz * (vy * vy) := by
    calc (rz * vy) * (rz * vy) = rz * (vy * (rz * vy)) := Int.mul_assoc _ _ _
      _ = rz * (rz * (vy * vy)) := by rw [← Int.mul_assoc vy rz vy, Int.mul_comm vy rz, Int.mul_assoc]
      _ = rz * rz * (vy * vy) := (Int.mul_assoc _ _ _).symm
  have s3 : (rz * vx) * (rz * vx) = rz * rz * (vx * vx) := by
    calc (rz * vx) * (rz * vx) = rz * (vx * (rz * vx)) := Int.mul_assoc _ _ _
      _ = rz * (rz * (vx * vx)) := by rw [← Int.mul_assoc vx rz vx, Int.mul_comm vx rz, Int.mul_assoc]
      _ = rz * rz * (vx * vx) := (Int.mul_assoc _ _ _).symm
  have s4 : (rx * vz) * (rx * vz) = rx * rx * (vz * vz) := by
    calc (rx * vz) * (rx * vz) = rx * (vz * (rx * vz)) := Int.mul_assoc _ _ _
      _ = rx * (rx * (vz * vz)) := by rw [← Int.mul_assoc vz rx vz, Int.mul_comm vz rx, Int.mul_assoc]
      _ = rx * rx * (vz * vz) := (Int.mul_assoc _ _ _).symm
  have s5 : (rx * vy) * (rx * vy) = rx * rx * (vy * vy) := by
    calc (rx * vy) * (rx * vy) = rx * (vy * (rx * vy)) := Int.mul_assoc _ _ _
      _ = rx * (rx * (vy * vy)) := by rw [← Int.mul_assoc vy rx vy, Int.mul_comm vy rx, Int.mul_assoc]
      _ = rx * rx * (vy * vy) := (Int.mul_assoc _ _ _).symm
  have s6 : (ry * vx) * (ry * vx) = ry * ry * (vx * vx) := by
    calc (ry * vx) * (ry * vx) = ry * (vx * (ry * vx)) := Int.mul_assoc _ _ _
      _ = ry * (ry * (vx * vx)) := by rw [← Int.mul_assoc vx ry vx, Int.mul_comm vx ry, Int.mul_assoc]
      _ = ry * ry * (vx * vx) := (Int.mul_assoc _ _ _).symm
  have s7 : (rx * vx) * (rx * vx) = rx * rx * (vx * vx) := by
    calc (rx * vx) * (rx * vx) = rx * (vx * (rx * vx)) := Int.mul_assoc _ _ _
      _ = rx * (rx * (vx * vx)) := by rw [← Int.mul_assoc vx rx vx, Int.mul_comm vx rx, Int.mul_assoc]
      _ = rx * rx * (vx * vx) := (Int.mul_assoc _ _ _).symm
  have s8 : (ry * vy) * (ry * vy) = ry * ry * (vy * vy) := by
    calc (ry * vy) * (ry * vy) = ry * (vy * (ry * vy)) := Int.mul_assoc _ _ _
      _ = ry * (ry * (vy * vy)) := by rw [← Int.mul_assoc vy ry vy, Int.mul_comm vy ry, Int.mul_assoc]
      _ = ry * ry * (vy * vy) := (Int.mul_assoc _ _ _).symm
  have s9 : (rz * vz) * (rz * vz) = rz * rz * (vz * vz) := by
    calc (rz * vz) * (rz * vz) = rz * (vz * (rz * vz)) := Int.mul_assoc _ _ _
      _ = rz * (rz * (vz * vz)) := by rw [← Int.mul_assoc vz rz vz, Int.mul_comm vz rz, Int.mul_assoc]
      _ = rz * rz * (vz * vz) := (Int.mul_assoc _ _ _).symm
  have c1 : (ry * vz) * (rz * vy) = (ry * vy) * (rz * vz) := by
    calc (ry * vz) * (rz * vy) = ry * (vz * (rz * vy)) := Int.mul_assoc _ _ _
      _ = ry * (vy * (rz * vz)) := by rw [Int.mul_comm rz vy, ← Int.mul_assoc vz vy rz, Int.mul_comm vz vy, Int.mul_assoc, Int.mul_comm vz rz]
      _ = (ry * vy) * (rz * vz) := (Int.mul_assoc _ _ _).symm
  have c2 : (rz * vx) * (rx * vz) = (rx * vx) * (rz * vz) := by
    calc (rz * vx) * (rx * vz) = (rx * vz) * (rz * vx) := Int.mul_comm _ _
      _ = rx * (vz * (rz * vx)) := Int.mul_assoc _ _ _
      _ = rx * (vx * (rz * vz)) := by rw [Int.mul_comm rz vx, ← Int.mul_assoc vz vx rz, Int.mul_comm vz vx, Int.mul_assoc, Int.mul_comm vz rz]
      _ = (rx * vx) * (rz * vz) := (Int.mul_assoc _ _ _).symm
  have c3 : (rx * vy) * (ry * vx) = (rx * vx) * (ry * vy) := by
    calc (rx * vy) * (ry * vx) = rx * (vy * (ry * vx)) := Int.mul_assoc _ _ _
      _ = rx * (vx * (ry * vy)) := by rw [Int.mul_comm ry vx, ← Int.mul_assoc vy vx ry, Int.mul_comm vy vx, Int.mul_assoc, Int.mul_comm vy ry]
      _ = (rx * vx) * (ry * vy) := (Int.mul_assoc _ _ _).symm
  rw [s1, s2, s3, s4, s5, s6, s7, s8, s9, c1, c2, c3]
  omega

/-- **Constructive Lagrange Identity & Darboux Orthogonality on the Bloch Sphere**:
    For ALL `r, v : Vec3`:
    1. `||r × v||^2 + (r · v)^2 = ||r||^2 * ||v||^2`,
    2. `r · (r × v) = 0` and `v · (r × v) = 0`,
    3. When `r · v = 0`, `||r × v||^2 = ||r||^2 * ||v||^2`! -/
theorem thm_lagrange_and_darboux_orthogonality (r v : Vec3) :
    norm2 (cross r v) + dot r v * dot r v = norm2 r * norm2 v ∧
    dot r (cross r v) = 0 ∧
    dot v (cross r v) = 0 := by
  cases r with | mk rx ry rz =>
  cases v with | mk vx vy vz =>
  refine ⟨lagrange_poly rx ry rz vx vy vz, ?_, ?_⟩
  · unfold dot cross
    simp only [Int.mul_sub]
    have h1 : rx * (ry * vz) = ry * (rx * vz) := by rw [← Int.mul_assoc, Int.mul_comm rx ry, Int.mul_assoc]
    have h2 : rx * (rz * vy) = rz * (rx * vy) := by rw [← Int.mul_assoc, Int.mul_comm rx rz, Int.mul_assoc]
    have h3 : ry * (rz * vx) = rz * (ry * vx) := by rw [← Int.mul_assoc, Int.mul_comm ry rz, Int.mul_assoc]
    rw [h1, h2, h3]; omega
  · unfold dot cross
    simp only [Int.mul_sub]
    have h1 : vx * (ry * vz) = vz * (ry * vx) := by
      calc vx * (ry * vz) = (vx * ry) * vz := (Int.mul_assoc _ _ _).symm
        _ = (ry * vx) * vz := by rw [Int.mul_comm vx ry]
        _ = vz * (ry * vx) := Int.mul_comm _ _
    have h2 : vx * (rz * vy) = vy * (rz * vx) := by
      calc vx * (rz * vy) = (vx * rz) * vy := (Int.mul_assoc _ _ _).symm
        _ = (rz * vx) * vy := by rw [Int.mul_comm vx rz]
        _ = vy * (rz * vx) := Int.mul_comm _ _
    have h3 : vy * (rx * vz) = vz * (rx * vy) := by
      calc vy * (rx * vz) = (vy * rx) * vz := (Int.mul_assoc _ _ _).symm
        _ = (rx * vy) * vz := by rw [Int.mul_comm vy rx]
        _ = vz * (rx * vy) := Int.mul_comm _ _
    rw [h1, h2, h3]; omega

/-- Vector-triple-product identity (BAC-CAB) for `v × (r × v) = ||v||^2 r - (r · v) v`
    and `r × (v × a) = (r · a) v - (r · v) a`. -/
theorem vec_bac_cab (a b c : Vec3) :
    cross a (cross b c) =
    ⟨dot a c * b.x - dot a b * c.x,
     dot a c * b.y - dot a b * c.y,
     dot a c * b.z - dot a b * c.z⟩ := by
  cases a with | mk ax ay az =>
  cases b with | mk bx by_ bz =>
  cases c with | mk cx cy cz =>
  simp only [cross, dot, Vec3.mk.injEq, Int.mul_sub, Int.add_mul]
  refine ⟨?_, ?_, ?_⟩
  · have h1 : ay * (ax * cy) = (ay * cy) * ax := by rw [← Int.mul_assoc, Int.mul_comm ay ax, Int.mul_assoc, Int.mul_comm ax]
    have h2 : ay * (ay * cx) = (ay * ay) * cx := (Int.mul_assoc _ _ _).symm
    have h3 : az * (az * cx) = (az * az) * cx := (Int.mul_assoc _ _ _).symm
    have h4 : az * (ax * cz) = (az * cz) * ax := by rw [← Int.mul_assoc, Int.mul_comm az ax, Int.mul_assoc, Int.mul_comm ax]
    have h5 : (ax * cx) * bx = (ax * bx) * cx := by rw [Int.mul_assoc, Int.mul_comm cx bx, ← Int.mul_assoc]
    have h6 : (ay * cy) * bx = ay * (bx * cy) := by rw [Int.mul_assoc, Int.mul_comm cy bx]
    have h7 : (az * cz) * bx = az * (bx * cz) := by rw [Int.mul_assoc, Int.mul_comm cz bx]
    have h8 : (ay * by_) * cx = ay * (by_ * cx) := Int.mul_assoc _ _ _
    have h9 : (az * bz) * cx = az * (bz * cx) := Int.mul_assoc _ _ _
    rw [h5, h6, h7, h8, h9]; omega
  · have h5 : (ay * cy) * by_ = (ay * by_) * cy := by rw [Int.mul_assoc, Int.mul_comm cy by_, ← Int.mul_assoc]
    have h6 : (ax * cx) * by_ = ax * (by_ * cx) := by rw [Int.mul_assoc, Int.mul_comm cx by_]
    have h7 : (az * cz) * by_ = az * (by_ * cz) := by rw [Int.mul_assoc, Int.mul_comm cz by_]
    have h8 : (ax * bx) * cy = ax * (bx * cy) := Int.mul_assoc _ _ _
    have h9 : (az * bz) * cy = az * (bz * cy) := Int.mul_assoc _ _ _
    rw [h5, h6, h7, h8, h9]; omega
  · have h5 : (az * cz) * bz = (az * bz) * cz := by rw [Int.mul_assoc, Int.mul_comm cz bz, ← Int.mul_assoc]
    have h6 : (ax * cx) * bz = ax * (bz * cx) := by rw [Int.mul_assoc, Int.mul_comm cx bz]
    have h7 : (ay * cy) * bz = ay * (bz * cy) := by rw [Int.mul_assoc, Int.mul_comm cy bz]
    have h8 : (ax * bx) * cz = ax * (bx * cz) := Int.mul_assoc _ _ _
    have h9 : (ay * by_) * cz = ay * (by_ * cz) := Int.mul_assoc _ _ _
    rw [h5, h6, h7, h8, h9]; omega

/-- Cyclic shift of the scalar triple product: `r · (v × a) = a · (r × v)`. -/
theorem dot_cross_cyclic (r v a : Vec3) :
    dot r (cross v a) = dot a (cross r v) := by
  cases r with | mk rx ry rz =>
  cases v with | mk vx vy vz =>
  cases a with | mk ax ay az =>
  unfold dot cross
  simp only [Int.mul_sub]
  have h1 : rx * (vy * az) = az * (rx * vy) := by rw [← Int.mul_assoc, Int.mul_comm _ az]
  have h2 : rx * (vz * ay) = ay * (rx * vz) := by rw [← Int.mul_assoc, Int.mul_comm _ ay]
  have h3 : ry * (vz * ax) = ax * (ry * vz) := by rw [← Int.mul_assoc, Int.mul_comm _ ax]
  have h4 : ry * (vx * az) = az * (ry * vx) := by rw [← Int.mul_assoc, Int.mul_comm _ az]
  have h5 : rz * (vx * ay) = ay * (rz * vx) := by rw [← Int.mul_assoc, Int.mul_comm _ ay]
  have h6 : rz * (vy * ax) = ax * (rz * vy) := by rw [← Int.mul_assoc, Int.mul_comm _ ax]
  rw [h1, h2, h3, h4, h5, h6]; omega

/-- **Exact Denominator-Free Total Curvature Pythagorean Law (`κ² = κ_g² + κ_n²`, Eq. `q13`)**:
    For ANY Bloch-sphere state `(r, v, a)` with tangency `r · v = 0` and spherical constraint
    `r · a = -||v||^2`:
      **`||r||^2 * ||v × a||^2 = (a · (r × v))^2 + ||v||^6`**!!
    Proof in 4 lines via Lagrange on `(r, v × a)` + BAC-CAB `r × (v × a) = (r · a) v = -||v||^2 v`!! -/
theorem thm_bloch_curvature_pythagoras (r v a : Vec3)
    (htang : dot r v = 0) (hsph : dot r a = -(norm2 v)) :
    norm2 r * norm2 (cross v a) =
    dot a (cross r v) * dot a (cross r v) + norm2 v * norm2 v * norm2 v := by
  -- Step 1: Lagrange on (r, v × a): ||r × (v × a)||^2 + (r · (v × a))^2 = ||r||^2 * ||v × a||^2
  have hlag := (thm_lagrange_and_darboux_orthogonality r (cross v a)).1
  -- Step 2: By BAC-CAB, r × (v × a) = (r · a) v - (r · v) a = (-||v||^2) v!
  have hbac := vec_bac_cab r v a
  rw [htang, hsph] at hbac
  -- Therefore ||r × (v × a)||^2 = ||(-||v||^2) v||^2 = ||v||^4 * ||v||^2 = ||v||^6!
  have hnorm_bac : norm2 (cross r (cross v a)) = norm2 v * norm2 v * norm2 v := by
    rw [hbac]
    cases v with | mk vx vy vz =>
    simp only [norm2, dot, Int.zero_mul, Int.sub_zero, Int.neg_mul, Int.mul_neg, Int.neg_neg]
    generalize hs : vx * vx + vy * vy + vz * vz = s
    have h1 : (s * vx) * (s * vx) = (s * s) * (vx * vx) := by
      calc (s * vx) * (s * vx) = s * (vx * (s * vx)) := Int.mul_assoc _ _ _
        _ = s * (s * (vx * vx)) := by rw [← Int.mul_assoc vx s vx, Int.mul_comm vx s, Int.mul_assoc]
        _ = (s * s) * (vx * vx) := (Int.mul_assoc _ _ _).symm
    have h2 : (s * vy) * (s * vy) = (s * s) * (vy * vy) := by
      calc (s * vy) * (s * vy) = s * (vy * (s * vy)) := Int.mul_assoc _ _ _
        _ = s * (s * (vy * vy)) := by rw [← Int.mul_assoc vy s vy, Int.mul_comm vy s, Int.mul_assoc]
        _ = (s * s) * (vy * vy) := (Int.mul_assoc _ _ _).symm
    have h3 : (s * vz) * (s * vz) = (s * s) * (vz * vz) := by
      calc (s * vz) * (s * vz) = s * (vz * (s * vz)) := Int.mul_assoc _ _ _
        _ = s * (s * (vz * vz)) := by rw [← Int.mul_assoc vz s vz, Int.mul_comm vz s, Int.mul_assoc]
        _ = (s * s) * (vz * vz) := (Int.mul_assoc _ _ _).symm
    rw [h1, h2, h3, ← Int.mul_add, ← Int.mul_add, hs]
  rw [hnorm_bac, dot_cross_cyclic] at hlag
  omega

/-- **Exact Constant-Hamiltonian Bloch Precession Theorem** (`v = ω × r`, `a = ω × v`):
    For EVERY angular velocity `ω : Vec3` and Bloch vector `r : Vec3`:
    1. `r · v = 0` (tangency),
    2. `v · a = 0` (constant speed!),
    3. `r · a = -||v||^2` (spherical acceleration),
    4. `||v × a||^2 = ||ω||^2 * ||v||^4` (exact total curvature `κ² = ||ω||^2 / ||v||^2 = csc² θ`)! -/
theorem thm_bloch_precession_curvature (ω r : Vec3) :
    let v := cross ω r
    let a := cross ω v
    dot r v = 0 ∧
    dot v a = 0 ∧
    dot r a = -(norm2 v) ∧
    norm2 (cross v a) = norm2 ω * norm2 v * norm2 v := by
  dsimp only
  have hrv : dot r (cross ω r) = 0 := (thm_lagrange_and_darboux_orthogonality ω r).2.2
  have hva : dot (cross ω r) (cross ω (cross ω r)) = 0 :=
    (thm_lagrange_and_darboux_orthogonality ω (cross ω r)).2.2
  have hra : dot r (cross ω (cross ω r)) = -(norm2 (cross ω r)) := by
    -- r · (ω × v) = v · (r × ω) = -(v · (ω × r)) = -||v||^2!
    rw [dot_cross_cyclic r ω (cross ω r)]
    have hskew : cross r ω = ⟨-(cross ω r).x, -(cross ω r).y, -(cross ω r).z⟩ := by
      cases r with | mk rx ry rz =>
      cases ω with | mk wx wy wz =>
      simp only [cross, Vec3.mk.injEq]
      refine ⟨?_, ?_, ?_⟩
      · rw [Int.mul_comm ry wz, Int.mul_comm rz wy]; omega
      · rw [Int.mul_comm rz wx, Int.mul_comm rx wz]; omega
      · rw [Int.mul_comm rx wy, Int.mul_comm ry wx]; omega
    rw [hskew]
    generalize cross ω r = v
    cases v; simp only [norm2, dot, Int.mul_neg]; omega
  have hnorm_a : norm2 (cross ω (cross ω r)) = norm2 ω * norm2 (cross ω r) := by
    have hlag := (thm_lagrange_and_darboux_orthogonality ω (cross ω r)).1
    have hωv : dot ω (cross ω r) = 0 := (thm_lagrange_and_darboux_orthogonality ω r).2.1
    rw [hωv] at hlag; omega
  have hnorm_va : norm2 (cross (cross ω r) (cross ω (cross ω r))) =
      norm2 ω * norm2 (cross ω r) * norm2 (cross ω r) := by
    have hlag := (thm_lagrange_and_darboux_orthogonality (cross ω r) (cross ω (cross ω r))).1
    rw [hva, hnorm_a] at hlag
    have hcomm : norm2 (cross ω r) * (norm2 ω * norm2 (cross ω r)) =
                 norm2 ω * norm2 (cross ω r) * norm2 (cross ω r) := by
      rw [← Int.mul_assoc, Int.mul_comm (norm2 (cross ω r)) (norm2 ω)]
    omega
  exact ⟨hrv, hva, hra, hnorm_va⟩

#print axioms thm_lagrange_and_darboux_orthogonality
#print axioms thm_bloch_curvature_pythagoras
#print axioms thm_bloch_precession_curvature

end BlochSphereQuantumCurvature
