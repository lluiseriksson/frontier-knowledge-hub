/-
  Beyond Fisher Information — Exact Polynomial Identifiability Separation Witness:
  g_1(t) = (2t, 2t^3, 0, 0) vs g_2(t) = (2(t - t^3), 2t^2, t^2, t^2)
  Have IDENTICAL Fisher Information I_1(t) = I_2(t) = 4 + 36 t^4 at EVERY t,
  Yet g_1 Is Globally Identifying (||g_1(t1)-g_1(t2)||^2 >= 4(t1-t2)^2)
  While g_2 Collides Globally at g_2(+1) = g_2(-1)!

  Original paper: Mojtaba Soltanalian (arXiv:2612.02099)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace BeyondFisherGeometry

/-- Four-sensor mean-field observation vector in `ℤ^4`. -/
structure Vec4 where
  x0 : Int
  x1 : Int
  x2 : Int
  x3 : Int

def normSq4 (v : Vec4) : Int :=
  v.x0 * v.x0 + v.x1 * v.x1 + v.x2 * v.x2 + v.x3 * v.x3

def distSq4 (u v : Vec4) : Int :=
  (u.x0 - v.x0) * (u.x0 - v.x0) +
  (u.x1 - v.x1) * (u.x1 - v.x1) +
  (u.x2 - v.x2) * (u.x2 - v.x2) +
  (u.x3 - v.x3) * (u.x3 - v.x3)

/-- Experiment 1: `g_1(t) = (2 t, 2 t^3, 0, 0)`, Jacobian `g_1'(t) = (2, 6 t^2, 0, 0)`. -/
def g1 (t : Int) : Vec4 := ⟨2 * t, 2 * (t * t * t), 0, 0⟩
def g1Prime (t : Int) : Vec4 := ⟨2, 6 * (t * t), 0, 0⟩

/-- Experiment 2: `g_2(t) = (2(t - t^3), 2 t^2, t^2, t^2)`,
    Jacobian `g_2'(t) = (2(1 - 3 t^2), 4 t, 2 t, 2 t)`. -/
def g2 (t : Int) : Vec4 := ⟨2 * (t - t * t * t), 2 * (t * t), t * t, t * t⟩
def g2Prime (t : Int) : Vec4 := ⟨2 * (1 - 3 * (t * t)), 4 * t, 2 * t, 2 * t⟩

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  if h : 0 ≤ x then
    exact Int.mul_nonneg h h
  else
    have hn : 0 ≤ -x := by omega
    have hp := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hp
    exact hp

/-- **Theorem 1 (Identical Local Fisher Information Everywhere `I_1(t) = I_2(t) = 4 + 36 t^4`):**
    For EVERY parameter `t : Int`, Experiment 1 and Experiment 2 have the EXACT same
    Fisher information `‖g_1'(t)‖^2 = ‖g_2'(t)‖^2 = 4 + 36 t^4`. -/
theorem identical_fisher_information_everywhere (t : Int) :
    normSq4 (g1Prime t) = 4 + 36 * ((t * t) * (t * t)) ∧
    normSq4 (g2Prime t) = 4 + 36 * ((t * t) * (t * t)) := by
  let s := t * t
  have h1 : (6 * s) * (6 * s) = 36 * (s * s) := by
    calc (6 * s) * (6 * s) = 6 * (s * (6 * s)) := Int.mul_assoc _ _ _
      _ = 6 * (6 * (s * s)) := by rw [← Int.mul_assoc s 6 s, Int.mul_comm s 6, Int.mul_assoc]
      _ = 36 * (s * s) := by rw [← Int.mul_assoc]; rfl
  have h2a : (2 * (1 - 3 * s)) * (2 * (1 - 3 * s)) = 4 - 24 * s + 36 * (s * s) := by
    have h4 : (2 * (1 - 3 * s)) * (2 * (1 - 3 * s)) = 4 * ((1 - 3 * s) * (1 - 3 * s)) := by
      calc (2 * (1 - 3 * s)) * (2 * (1 - 3 * s))
          = 2 * ((1 - 3 * s) * (2 * (1 - 3 * s))) := Int.mul_assoc _ _ _
        _ = 2 * (2 * ((1 - 3 * s) * (1 - 3 * s))) := by
            rw [← Int.mul_assoc (1 - 3 * s) 2 (1 - 3 * s), Int.mul_comm (1 - 3 * s) 2, Int.mul_assoc]
        _ = 4 * ((1 - 3 * s) * (1 - 3 * s)) := by rw [← Int.mul_assoc]; rfl
    have hsq : (1 - 3 * s) * (1 - 3 * s) = 1 - 6 * s + 9 * (s * s) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.one_mul, Int.mul_one]
      have h9 : (3 * s) * (3 * s) = 9 * (s * s) := by
        calc (3 * s) * (3 * s) = 3 * (s * (3 * s)) := Int.mul_assoc _ _ _
          _ = 3 * (3 * (s * s)) := by rw [← Int.mul_assoc s 3 s, Int.mul_comm s 3, Int.mul_assoc]
          _ = 9 * (s * s) := by rw [← Int.mul_assoc]; rfl
      rw [h9]
      omega
    rw [h4, hsq]
    omega
  have h2b : (4 * t) * (4 * t) = 16 * s := by
    calc (4 * t) * (4 * t) = 4 * (t * (4 * t)) := Int.mul_assoc _ _ _
      _ = 4 * (4 * s) := by rw [← Int.mul_assoc t 4 t, Int.mul_comm t 4, Int.mul_assoc]
      _ = 16 * s := by rw [← Int.mul_assoc]; rfl
  have h2c : (2 * t) * (2 * t) = 4 * s := by
    calc (2 * t) * (2 * t) = 2 * (t * (2 * t)) := Int.mul_assoc _ _ _
      _ = 2 * (2 * s) := by rw [← Int.mul_assoc t 2 t, Int.mul_comm t 2, Int.mul_assoc]
      _ = 4 * s := by rw [← Int.mul_assoc]; rfl
  constructor
  · unfold normSq4 g1Prime; dsimp only; change 2 * 2 + (6 * s) * (6 * s) + 0 * 0 + 0 * 0 = 4 + 36 * (s * s)
    rw [h1]; omega
  · unfold normSq4 g2Prime; dsimp only
    change (2 * (1 - 3 * s)) * (2 * (1 - 3 * s)) + (4 * t) * (4 * t) + (2 * t) * (2 * t) + (2 * t) * (2 * t) =
           4 + 36 * (s * s)
    rw [h2a, h2b, h2c]
    omega

/-- **Theorem 2 (Global Identifiability of `g_1` vs Complete Collision of `g_2`):**
    (a) Experiment 1 satisfies the global separation lower bound
        `‖g_1(t1) - g_1(t2)‖^2 ≥ 4 * (t1 - t2)^2` for ALL `t1, t2 : Int`, hence is globally injective.
    (b) Experiment 2 collides identically at distinct parameters `t = 1 ≠ -1`:
        `g_2(1) = g_2(-1) = (0, 2, 1, 1)` (`distSq4 (g2 1) (g2 (-1)) = 0`), whereas
        `distSq4 (g1 1) (g1 (-1)) = 32`! -/
theorem global_identifiability_vs_collision :
    (∀ t1 t2 : Int, 4 * ((t1 - t2) * (t1 - t2)) ≤ distSq4 (g1 t1) (g1 t2)) ∧
    (∀ t1 t2 : Int, g1 t1 = g1 t2 → t1 = t2) ∧
    (g2 1 = g2 (-1) ∧ distSq4 (g2 1) (g2 (-1)) = 0 ∧ distSq4 (g1 1) (g1 (-1)) = 32) := by
  refine ⟨?_, ?_, ?_⟩
  · intro t1 t2
    unfold distSq4 g1
    dsimp only
    have h4 : (2 * t1 - 2 * t2) * (2 * t1 - 2 * t2) = 4 * ((t1 - t2) * (t1 - t2)) := by
      have hf : 2 * t1 - 2 * t2 = 2 * (t1 - t2) := (Int.mul_sub 2 t1 t2).symm
      rw [hf]
      calc (2 * (t1 - t2)) * (2 * (t1 - t2))
          = 2 * ((t1 - t2) * (2 * (t1 - t2))) := Int.mul_assoc _ _ _
        _ = 2 * (2 * ((t1 - t2) * (t1 - t2))) := by
            rw [← Int.mul_assoc (t1 - t2) 2 (t1 - t2), Int.mul_comm (t1 - t2) 2, Int.mul_assoc]
        _ = 4 * ((t1 - t2) * (t1 - t2)) := by rw [← Int.mul_assoc]; rfl
    have hnn := sq_nonneg (2 * (t1 * t1 * t1) - 2 * (t2 * t2 * t2))
    rw [h4]
    omega
  · intro t1 t2 heq
    have h0 : 2 * t1 = 2 * t2 := congrArg Vec4.x0 heq
    omega
  · exact ⟨rfl, rfl, rfl⟩

#print axioms identical_fisher_information_everywhere
#print axioms global_identifiability_vs_collision

end BeyondFisherGeometry
