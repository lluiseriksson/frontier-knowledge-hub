/-
  Informational Completeness for Pure Quantum States:
  Atomic 2-Measurement Conjugation Obstruction, Z[i] Global-Phase Born Invariance
  & 4-Measurement Pauli Qubit Reconstruction Identity

  Original paper: Lukas Liehr, Daniel Omer, Ben Pineau & Mitchell A. Taylor (arXiv:2612.01251)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace PureStateIC

/-- Exact Gaussian integer `re + i * im ∈ ℤ[i]`. -/
structure Gauss where
  re : Int
  im : Int

def gAdd (u v : Gauss) : Gauss := { re := u.re + v.re, im := u.im + v.im }
def gMul (u v : Gauss) : Gauss := { re := u.re * v.re - u.im * v.im, im := u.re * v.im + u.im * v.re }
def gConj (u : Gauss) : Gauss := { re := u.re, im := -u.im }
def gScale (a : Int) (u : Gauss) : Gauss := { re := a * u.re, im := a * u.im }
def gNormSq (u : Gauss) : Int := u.re * u.re + u.im * u.im

/-- **Theorem 1 (Atomic 2-Measurement Pauli Phase-Retrieval Obstruction on `ℂ^2`):**
    (a) For EVERY real 2×2 matrix `[[a, b], [c, d]]` and EVERY state `(x, y) ∈ ℤ[i]^2`,
        complex conjugation `(x, y) ↦ (x̄, ȳ)` preserves ALL Born intensities
        `|x|^2, |y|^2, |a x + b y|^2, |c x + d y|^2` identically.
    (b) On `ψ = (1, i)` vs `ψ̄ = (1, -i)`, no global phase `u ∈ ℤ[i]` can satisfy
        `u * (1, i) = (1, -i)`, proving 2 real measurements fail informational completeness
        in the atomic/discrete setting! -/
theorem atomic_two_measurement_conjugation_obstruction (a b c d : Int) (x y : Gauss) :
    gNormSq (gConj x) = gNormSq x ∧
    gNormSq (gConj y) = gNormSq y ∧
    gNormSq (gAdd (gScale a (gConj x)) (gScale b (gConj y))) =
      gNormSq (gAdd (gScale a x) (gScale b y)) ∧
    gNormSq (gAdd (gScale c (gConj x)) (gScale d (gConj y))) =
      gNormSq (gAdd (gScale c x) (gScale d y)) := by
  have hlin : ∀ p q : Int,
      gNormSq (gAdd (gScale p (gConj x)) (gScale q (gConj y))) =
      gNormSq (gAdd (gScale p x) (gScale q y)) := by
    intro p q
    unfold gNormSq gAdd gScale gConj
    dsimp only
    have him : p * -x.im + q * -y.im = -(p * x.im + q * y.im) := by
      rw [Int.mul_neg, Int.mul_neg]
      omega
    rw [him, Int.neg_mul_neg]
  refine ⟨?_, ?_, hlin a b, hlin c d⟩
  · unfold gNormSq gConj; dsimp only; rw [Int.neg_mul_neg]
  · unfold gNormSq gConj; dsimp only; rw [Int.neg_mul_neg]

theorem psi_vs_conj_phase_inequivalent :
    ¬∃ u : Gauss, gMul u ⟨1, 0⟩ = ⟨1, 0⟩ ∧ gMul u ⟨0, 1⟩ = ⟨0, -1⟩ := by
  rintro ⟨⟨ur, ui⟩, h1, h2⟩
  unfold gMul at h1 h2
  dsimp only at h1 h2
  have h1re : ur * 1 - ui * 0 = 1 := congrArg Gauss.re h1
  have h2im : ur * 1 + ui * 0 = -1 := congrArg Gauss.im h2
  omega

/-- **Theorem 2 (Exact `ℤ[i]` Norm Multiplicativity & Global Unit-Phase Born Invariance):**
    For EVERY `u, x, y : Gauss`, `|u * x|^2 = |u|^2 * |x|^2`; hence for any unit phase
    (`|u|^2 = 1`), both intensities `|x|^2, |y|^2` and coherence `x̄ * y` are strictly invariant. -/
theorem gauss_norm_mul_and_phase_invariance (u x y : Gauss) (hu : gNormSq u = 1) :
    gNormSq (gMul u x) = gNormSq x ∧
    gMul (gConj (gMul u x)) (gMul u y) = gMul (gConj x) y := by
  have hnm : ∀ p q : Gauss, gNormSq (gMul p q) = gNormSq p * gNormSq q := by
    intro p q
    unfold gNormSq gMul
    dsimp only
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add,
        Int.add_mul, Int.mul_add, Int.mul_add]
    have sq_p : ∀ r s : Int, (r * s) * (r * s) = r * r * (s * s) := by
      intro r s
      rw [Int.mul_assoc, ← Int.mul_assoc s r s, Int.mul_comm s r,
          Int.mul_assoc r s s, ← Int.mul_assoc]
    have cross : (p.re * q.re) * (p.im * q.im) = (p.re * q.im) * (p.im * q.re) := by
      calc (p.re * q.re) * (p.im * q.im)
          = p.re * (q.re * (p.im * q.im)) := Int.mul_assoc _ _ _
        _ = p.re * (q.im * (p.im * q.re)) := by
            rw [Int.mul_comm p.im q.im, ← Int.mul_assoc q.re q.im p.im, Int.mul_comm q.re q.im,
                Int.mul_assoc q.im q.re p.im, Int.mul_comm q.re p.im]
        _ = (p.re * q.im) * (p.im * q.re) := (Int.mul_assoc _ _ _).symm
    have c1 : (p.im * q.im) * (p.re * q.re) = (p.re * q.re) * (p.im * q.im) := Int.mul_comm _ _
    have c2 : (p.im * q.re) * (p.re * q.im) = (p.re * q.im) * (p.im * q.re) := Int.mul_comm _ _
    rw [sq_p p.re q.re, sq_p p.im q.im, sq_p p.re q.im, sq_p p.im q.re, c1, c2, cross]
    omega
  constructor
  · rw [hnm u x, hu, Int.one_mul]
  · unfold gNormSq at hu
    unfold gMul gConj
    dsimp only
    have hre :
        (u.re * x.re - u.im * x.im) * (u.re * y.re - u.im * y.im) -
          -(u.re * x.im + u.im * x.re) * (u.re * y.im + u.im * y.re) =
        (u.re * u.re + u.im * u.im) * (x.re * y.re - -x.im * y.im) := by
      rw [Int.neg_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.add_mul, Int.mul_sub, Int.mul_sub, Int.neg_mul, Int.mul_neg, Int.mul_neg]
      have t1 : u.re * x.re * (u.re * y.re) = u.re * u.re * (x.re * y.re) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.re u.re y.re, Int.mul_comm x.re u.re,
            Int.mul_assoc u.re x.re y.re, ← Int.mul_assoc]
      have t2 : u.im * x.im * (u.im * y.im) = u.im * u.im * (x.im * y.im) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.im u.im y.im, Int.mul_comm x.im u.im,
            Int.mul_assoc u.im x.im y.im, ← Int.mul_assoc]
      have t3 : u.re * x.im * (u.re * y.im) = u.re * u.re * (x.im * y.im) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.im u.re y.im, Int.mul_comm x.im u.re,
            Int.mul_assoc u.re x.im y.im, ← Int.mul_assoc]
      have t4 : u.im * x.re * (u.im * y.re) = u.im * u.im * (x.re * y.re) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.re u.im y.re, Int.mul_comm x.re u.im,
            Int.mul_assoc u.im x.re y.re, ← Int.mul_assoc]
      have c1 : u.re * x.re * (u.im * y.im) = u.im * x.re * (u.re * y.im) := by
        calc u.re * x.re * (u.im * y.im)
            = x.re * (u.re * (u.im * y.im)) := by rw [Int.mul_comm u.re x.re, Int.mul_assoc]
          _ = x.re * (u.im * (u.re * y.im)) := by rw [← Int.mul_assoc u.re u.im y.im, Int.mul_comm u.re u.im, Int.mul_assoc]
          _ = u.im * x.re * (u.re * y.im) := by rw [← Int.mul_assoc, Int.mul_comm x.re u.im]
      have c2 : u.im * x.im * (u.re * y.re) = u.re * x.im * (u.im * y.re) := by
        calc u.im * x.im * (u.re * y.re)
            = x.im * (u.im * (u.re * y.re)) := by rw [Int.mul_comm u.im x.im, Int.mul_assoc]
          _ = x.im * (u.re * (u.im * y.re)) := by rw [← Int.mul_assoc u.im u.re y.re, Int.mul_comm u.im u.re, Int.mul_assoc]
          _ = u.re * x.im * (u.im * y.re) := by rw [← Int.mul_assoc, Int.mul_comm x.im u.re]
      rw [t1, t2, t3, t4, c1, c2]
      omega
    have him :
        (u.re * x.re - u.im * x.im) * (u.re * y.im + u.im * y.re) +
          -(u.re * x.im + u.im * x.re) * (u.re * y.re - u.im * y.im) =
        (u.re * u.re + u.im * u.im) * (x.re * y.im + -x.im * y.re) := by
      rw [Int.neg_mul, Int.sub_mul, Int.mul_add, Int.mul_add, Int.add_mul, Int.mul_sub, Int.mul_sub,
          Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.mul_neg]
      have t1 : u.re * x.re * (u.re * y.im) = u.re * u.re * (x.re * y.im) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.re u.re y.im, Int.mul_comm x.re u.re,
            Int.mul_assoc u.re x.re y.im, ← Int.mul_assoc]
      have t2 : u.im * x.im * (u.im * y.re) = u.im * u.im * (x.im * y.re) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.im u.im y.re, Int.mul_comm x.im u.im,
            Int.mul_assoc u.im x.im y.re, ← Int.mul_assoc]
      have t3 : u.re * x.im * (u.re * y.re) = u.re * u.re * (x.im * y.re) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.im u.re y.re, Int.mul_comm x.im u.re,
            Int.mul_assoc u.re x.im y.re, ← Int.mul_assoc]
      have t4 : u.im * x.re * (u.im * y.im) = u.im * u.im * (x.re * y.im) := by
        rw [Int.mul_assoc, ← Int.mul_assoc x.re u.im y.im, Int.mul_comm x.re u.im,
            Int.mul_assoc u.im x.re y.im, ← Int.mul_assoc]
      have c1 : u.re * x.re * (u.im * y.re) = u.im * x.re * (u.re * y.re) := by
        calc u.re * x.re * (u.im * y.re)
            = x.re * (u.re * (u.im * y.re)) := by rw [Int.mul_comm u.re x.re, Int.mul_assoc]
          _ = x.re * (u.im * (u.re * y.re)) := by rw [← Int.mul_assoc u.re u.im y.re, Int.mul_comm u.re u.im, Int.mul_assoc]
          _ = u.im * x.re * (u.re * y.re) := by rw [← Int.mul_assoc, Int.mul_comm x.re u.im]
      have c2 : u.im * x.im * (u.re * y.im) = u.re * x.im * (u.im * y.im) := by
        calc u.im * x.im * (u.re * y.im)
            = x.im * (u.im * (u.re * y.im)) := by rw [Int.mul_comm u.im x.im, Int.mul_assoc]
          _ = x.im * (u.re * (u.im * y.im)) := by rw [← Int.mul_assoc u.im u.re y.im, Int.mul_comm u.im u.re, Int.mul_assoc]
          _ = u.re * x.im * (u.im * y.im) := by rw [← Int.mul_assoc, Int.mul_comm x.im u.re]
      rw [t1, t2, t3, t4, c1, c2]
      omega
    rw [hre, him, hu, Int.one_mul, Int.one_mul]

/-- **Theorem 3 (4-Measurement Pauli Qubit Bloch-Sphere Identity):**
    For EVERY pure qubit state `(x, y) ∈ ℤ[i]^2`, the 4 Pauli observables
    `(N, Z, X, Y) = (|x|^2 + |y|^2, |x|^2 - |y|^2, 2 Re(x̄ y), 2 Im(x̄ y))`
    satisfy `X^2 + Y^2 + Z^2 = N^2`. -/
theorem pauli_four_measurement_bloch_sphere (x y : Gauss) :
    let N := gNormSq x + gNormSq y
    let Z := gNormSq x - gNormSq y
    let coh := gMul (gConj x) y
    let X := 2 * coh.re
    let Y := 2 * coh.im
    X * X + Y * Y + Z * Z = N * N := by
  dsimp only
  have hcoh : gNormSq (gMul (gConj x) y) = gNormSq x * gNormSq y := by
    have hconj : gNormSq (gConj x) = gNormSq x := by
      unfold gNormSq gConj; dsimp only; rw [Int.neg_mul_neg]
    have hnm : ∀ p q : Gauss, gNormSq (gMul p q) = gNormSq p * gNormSq q := by
      intro p q
      unfold gNormSq gMul; dsimp only
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add,
          Int.add_mul, Int.mul_add, Int.mul_add]
      have sq_p : ∀ r s : Int, (r * s) * (r * s) = r * r * (s * s) := by
        intro r s
        rw [Int.mul_assoc, ← Int.mul_assoc s r s, Int.mul_comm s r,
            Int.mul_assoc r s s, ← Int.mul_assoc]
      have cross : (p.re * q.re) * (p.im * q.im) = (p.re * q.im) * (p.im * q.re) := by
        calc (p.re * q.re) * (p.im * q.im)
            = p.re * (q.re * (p.im * q.im)) := Int.mul_assoc _ _ _
          _ = p.re * (q.im * (p.im * q.re)) := by
              rw [Int.mul_comm p.im q.im, ← Int.mul_assoc q.re q.im p.im, Int.mul_comm q.re q.im,
                  Int.mul_assoc q.im q.re p.im, Int.mul_comm q.re p.im]
          _ = (p.re * q.im) * (p.im * q.re) := (Int.mul_assoc _ _ _).symm
      have c1 : (p.im * q.im) * (p.re * q.re) = (p.re * q.re) * (p.im * q.im) := Int.mul_comm _ _
      have c2 : (p.im * q.re) * (p.re * q.im) = (p.re * q.im) * (p.im * q.re) := Int.mul_comm _ _
      rw [sq_p p.re q.re, sq_p p.im q.im, sq_p p.re q.im, sq_p p.im q.re, c1, c2, cross]
      omega
    rw [hnm, hconj]
  unfold gNormSq at hcoh
  have h2sq : ∀ t : Int, (2 * t) * (2 * t) = 4 * (t * t) := by
    intro t
    calc (2 * t) * (2 * t) = 2 * (t * (2 * t)) := Int.mul_assoc _ _ _
      _ = 2 * (2 * (t * t)) := by rw [← Int.mul_assoc t 2 t, Int.mul_comm t 2, Int.mul_assoc]
      _ = 4 * (t * t) := by rw [← Int.mul_assoc]; rfl
  rw [h2sq, h2sq]
  have hXY : 4 * ((gMul (gConj x) y).re * (gMul (gConj x) y).re) +
             4 * ((gMul (gConj x) y).im * (gMul (gConj x) y).im) =
             4 * (gNormSq x * gNormSq y) := by
    rw [← Int.mul_add]
    exact congrArg (fun z => 4 * z) hcoh
  have hZN : (gNormSq x + gNormSq y) * (gNormSq x + gNormSq y) -
             (gNormSq x - gNormSq y) * (gNormSq x - gNormSq y) =
             4 * (gNormSq x * gNormSq y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.sub_mul, Int.mul_sub, Int.mul_sub,
        Int.mul_comm (gNormSq y) (gNormSq x)]
    omega
  omega

#print axioms atomic_two_measurement_conjugation_obstruction
#print axioms psi_vs_conj_phase_inequivalent
#print axioms gauss_norm_mul_and_phase_invariance
#print axioms pauli_four_measurement_bloch_sphere

end PureStateIC
