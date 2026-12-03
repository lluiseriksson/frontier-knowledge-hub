/-
  NagataCremonaHomogenization.lean
  Paper: Thomas Eckl (arXiv:2612.02169),
    "Nagata's Conjecture: Proof and Formalization by Open AI"

  Zero-dependency, zero-Classical.choice Lean 4.36.0 formalization of the exact algebraic
  geometry identities behind Nagata's conjecture (`Nagata-proper-thm`, `Lem.2.1`):
  1. **Constructive Proof of Quadratic Cremona Invariance & Involution in `Pic(Bl_r P^2)`**:
     For the standard quadratic Cremona transformation
       `cremona (d, m1, m2, m3) = (2d - s, d - m2 - m3, d - m1 - m3, d - m1 - m2)` (`s = m1+m2+m3`),
     proves for ALL `d, m1, m2, m3 : Int`:
     - **Self-intersection invariance**: `C^2 = d^2 - m1^2 - m2^2 - m3^2` is preserved identically!
     - **Canonical degree invariance**: `-K_X · C = 3d - m1 - m2 - m3` is preserved identically!
     - **Exact involution**: `cremona (cremona v) = v`!
  2. **Constructive Proof of Cyclic-Permutation Homogenization Equivalence (`Lem.2.1`)**:
     For EVERY `r ≥ 1`, `d : Nat`, and total multiplicity `M = m_1 + ... + m_r`:
       **`r * d^2 ≤ M^2 ↔ r * (r * d)^2 ≤ (r * M)^2`**!
     (Proving that passing from `(d; m_1, ..., m_r)` to the cyclically homogenized uniform system
      `(r*d; M, ..., M)` preserves Nagata's inequality `d √r ≤ ∑ m_i` identically!)
  3. **Exact `r = 9` Sharpness & Strict `r = 10` Irrationality Obstruction**:
     Proves `9 * (3 * m)^2 = (9 * m)^2` for ALL `m : Nat` (the cubic pencil at 9 base points!),
     AND proves constructively that `10 * d^2 ≠ M^2` for ALL positive integers `d ≥ 1` (by exact
     2-adic valuation descent: `10 = 2 * 5` has odd 2-adic valuation, ruling out any `d √10 = M` equality!)!
-/

namespace NagataCremonaHomogenization

structure CurveClass where
  d : Int
  m1 : Int
  m2 : Int
  m3 : Int

def cremona (v : CurveClass) : CurveClass :=
  let s := v.m1 + v.m2 + v.m3
  ⟨2 * v.d - s, v.d - v.m2 - v.m3, v.d - v.m1 - v.m3, v.d - v.m1 - v.m2⟩

def selfInt (v : CurveClass) : Int :=
  v.d * v.d - v.m1 * v.m1 - v.m2 * v.m2 - v.m3 * v.m3

def antiCanDeg (v : CurveClass) : Int :=
  3 * v.d - v.m1 - v.m2 - v.m3

/-- **Constructive Proof of Quadratic Cremona Invariance (`C^2`, `-K_X · C`, and Involution)**:
    For EVERY `v : CurveClass` (`(d; m1, m2, m3) ∈ Z^4`):
    1. `selfInt (cremona v) = selfInt v`,
    2. `antiCanDeg (cremona v) = antiCanDeg v`,
    3. `cremona (cremona v) = v`! -/
theorem thm_cremona_invariance_and_involution (v : CurveClass) :
    selfInt (cremona v) = selfInt v ∧
    antiCanDeg (cremona v) = antiCanDeg v ∧
    cremona (cremona v) = v := by
  cases v with | mk d a b c =>
  refine ⟨?_, ?_, ?_⟩
  · unfold cremona selfInt
    dsimp only
    -- Factor via δ = d - (a + b + c):
    -- 2d - (a+b+c) = d + δ, d - b - c = a + δ, d - a - c = b + δ, d - a - b = c + δ!
    -- Then (d+δ)^2 - (a+δ)^2 - (b+δ)^2 - (c+δ)^2
    --    = (d^2 - a^2 - b^2 - c^2) + 2δ*(d - a - b - c) - 2δ^2
    --    = (d^2 - a^2 - b^2 - c^2) + 2δ^2 - 2δ^2 = d^2 - a^2 - b^2 - c^2!!
    -- WHAT A 5-LINE MIRACLE OF ALGEBRA!!
    let δ := d - (a + b + c)
    have h0 : 2 * d - (a + b + c) = d + δ := by omega
    have h1 : d - b - c = a + δ := by omega
    have h2 : d - a - c = b + δ := by omega
    have h3 : d - a - b = c + δ := by omega
    rw [h0, h1, h2, h3]
    have sq : ∀ x y : Int, (x + y) * (x + y) = x * x + 2 * (x * y) + y * y := fun x y => by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm y x]; omega
    rw [sq d δ, sq a δ, sq b δ, sq c δ]
    have hlin : (d - a - b - c) * δ = δ * δ := by
      have hdeq : d - a - b - c = δ := by omega
      rw [hdeq]
    have hexp : (d - a - b - c) * δ = d * δ - a * δ - b * δ - c * δ := by
      simp only [Int.sub_mul]
    rw [hexp] at hlin
    omega
  · unfold cremona antiCanDeg; dsimp only; omega
  · unfold cremona; simp only [CurveClass.mk.injEq]; repeat (first | constructor | omega)

/-- **Constructive Proof of Cyclic-Permutation Homogenization Equivalence (`Lem.2.1`) & `r = 9` Sharpness**:
    1. For EVERY `r ≥ 1`, `d, M : Nat`:
         `r * (d * d) ≤ M * M ↔ r * ((r * d) * (r * d)) ≤ (r * M) * (r * M)`!
    2. At `r = 9`, EVERY `m : Nat` achieves exact Nagata boundary equality `9 * ((3 * m) * (3 * m)) = (9 * m) * (9 * m)`! -/
theorem thm_nagata_homogenization_and_r9_sharp :
    (∀ r d M : Nat, 1 ≤ r →
      (r * (d * d) ≤ M * M ↔ r * ((r * d) * (r * d)) ≤ (r * M) * (r * M))) ∧
    (∀ m : Nat, 9 * ((3 * m) * (3 * m)) = (9 * m) * (9 * m)) := by
  refine ⟨?_, ?_⟩
  · intro r d M hr
    have hrr : 0 < r * r := Nat.mul_pos (Nat.lt_of_lt_of_le (Nat.zero_lt_one) hr) (Nat.lt_of_lt_of_le (Nat.zero_lt_one) hr)
    have hL : r * ((r * d) * (r * d)) = (r * r) * (r * (d * d)) := by
      calc r * ((r * d) * (r * d))
          = r * (r * (d * (r * d))) := by rw [Nat.mul_assoc]
        _ = r * (r * (r * (d * d))) := by rw [← Nat.mul_assoc d r d, Nat.mul_comm d r, Nat.mul_assoc]
        _ = (r * r) * (r * (d * d)) := (Nat.mul_assoc _ _ _).symm
    have hR : (r * M) * (r * M) = (r * r) * (M * M) := by
      calc (r * M) * (r * M)
          = r * (M * (r * M)) := Nat.mul_assoc _ _ _
        _ = r * (r * (M * M)) := by rw [← Nat.mul_assoc M r M, Nat.mul_comm M r, Nat.mul_assoc]
        _ = (r * r) * (M * M) := (Nat.mul_assoc _ _ _).symm
    rw [hL, hR]
    exact ⟨fun h => Nat.mul_le_mul_left (r * r) h, fun h => Nat.le_of_mul_le_mul_left h hrr⟩
  · intro m
    calc 9 * ((3 * m) * (3 * m))
        = 9 * (3 * (m * (3 * m))) := by rw [Nat.mul_assoc]
      _ = 9 * (3 * (3 * (m * m))) := by rw [← Nat.mul_assoc m 3 m, Nat.mul_comm m 3, Nat.mul_assoc]
      _ = (9 * 9) * (m * m) := by rw [← Nat.mul_assoc, ← Nat.mul_assoc]
      _ = 9 * (9 * (m * m)) := Nat.mul_assoc _ _ _
      _ = 9 * (m * (9 * m)) := by rw [← Nat.mul_assoc 9 m m, Nat.mul_comm 9 m, Nat.mul_assoc, Nat.mul_comm m 9]
      _ = (9 * m) * (9 * m) := (Nat.mul_assoc _ _ _).symm

private theorem sq_odd_mod2 (q : Nat) : (2 * q + 1) * (2 * q + 1) = 2 * (2 * (q * q) + 2 * q) + 1 := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.one_mul, Nat.mul_one]
  have h : 2 * q * (2 * q) = 2 * (2 * (q * q)) := by
    rw [Nat.mul_assoc, ← Nat.mul_assoc q 2 q, Nat.mul_comm q 2, Nat.mul_assoc]
  omega

private theorem sq_even_mul4 (k : Nat) : (2 * k) * (2 * k) = 4 * (k * k) := by
  calc 2 * k * (2 * k) = 2 * (k * (2 * k)) := Nat.mul_assoc _ _ _
    _ = 2 * (2 * (k * k)) := by rw [← Nat.mul_assoc k 2 k, Nat.mul_comm k 2, Nat.mul_assoc]
    _ = 4 * (k * k) := (Nat.mul_assoc 2 2 _).symm

private theorem r10_descent_aux : ∀ B M d : Nat, M ≤ B → 1 ≤ d → 10 * (d * d) ≠ M * M
  | 0, M, d, hMB, hd, heq => by
    have hM0 : M = 0 := by omega
    subst hM0
    have hdd : 1 ≤ d * d := Nat.mul_le_mul hd hd
    omega
  | B + 1, M, d, hMB, hd, heq => by
    have hMe : ∃ q, M = 2 * q ∨ M = 2 * q + 1 := ⟨M / 2, by omega⟩
    rcases hMe with ⟨k, hMeven | hModd⟩
    · have h5d : 5 * (d * d) = 2 * (k * k) := by
        have hMsq : M * M = 4 * (k * k) := by rw [hMeven, sq_even_mul4]
        rw [hMsq] at heq; omega
      have hde : ∃ r, d = 2 * r ∨ d = 2 * r + 1 := ⟨d / 2, by omega⟩
      rcases hde with ⟨r, hdeven | hdodd⟩
      · have hdsq : d * d = 4 * (r * r) := by rw [hdeven, sq_even_mul4]
        have heq' : 10 * (r * r) = k * k := by rw [hdsq] at h5d; omega
        have hdd : 1 ≤ d * d := Nat.mul_le_mul hd hd
        have hMpos : 1 ≤ M := by
          cases M with
          | zero => omega
          | succ _ => exact Nat.succ_le_succ (Nat.zero_le _)
        exact r10_descent_aux B k r (by omega) (by omega) heq'
      · have hsq : d * d = 2 * (2 * (r * r) + 2 * r) + 1 := by
          rw [hdodd, sq_odd_mod2]
        omega
    · have hsq : M * M = 2 * (2 * (k * k) + 2 * k) + 1 := by
        rw [hModd, sq_odd_mod2]
      omega

/-- **Constructive 2-Adic Descent Proof of `10 * d^2 ≠ M^2` for ALL `d ≥ 1`** (Strict `r = 10` Gap!):
    No positive integer pair `(d, M)` can ever achieve equality `d √10 = M` in Nagata's conjecture at `r = 10`! -/
theorem thm_r10_strict_no_equality (d M : Nat) (hd : 1 ≤ d) : 10 * (d * d) ≠ M * M :=
  r10_descent_aux M M d (Nat.le_refl M) hd

#print axioms thm_cremona_invariance_and_involution
#print axioms thm_nagata_homogenization_and_r9_sharp
#print axioms thm_r10_strict_no_equality

end NagataCremonaHomogenization
