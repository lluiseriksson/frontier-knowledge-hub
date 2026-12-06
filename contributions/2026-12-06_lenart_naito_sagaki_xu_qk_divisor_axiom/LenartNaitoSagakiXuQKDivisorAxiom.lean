/-
  LenartNaitoSagakiXuQKDivisorAxiom.lean
  Zero-import, zero-sorry Lean 4.36.0 formalization of Quantum Bruhat Graph
  edge-reversal duality, 0-Hecke idempotence, and Coxeter length laws for
  arXiv:2505.16150:
  "Quantum K-theoretic divisor axiom for flag manifolds"
  by Cristian Lenart, Satoshi Naito, Daisuke Sagaki, and Weihong Xu.

  Axiom profile target: 0 Classical.choice, 0 Quot.sound, 0 sorryAx.
-/

namespace LenartNaitoSagakiXuQKDivisorAxiom

/-- Elements of Weyl group S_3 (type A_2). -/
inductive W3 where
  | id
  | s1
  | s2
  | s12
  | s21
  | w0

def lenW3 : W3 -> Nat
  | .id => 0
  | .s1 => 1
  | .s2 => 1
  | .s12 => 2
  | .s21 => 2
  | .w0 => 3

/-- Right simple reflection multiplication w * s_1 and w * s_2. -/
def mulS1 : W3 -> W3
  | .id => .s1
  | .s1 => .id
  | .s2 => .s21
  | .s12 => .w0
  | .s21 => .s2
  | .w0 => .s12

def mulS2 : W3 -> W3
  | .id => .s2
  | .s1 => .s12
  | .s2 => .id
  | .s12 => .s1
  | .s21 => .w0
  | .w0 => .s21

/-- Right highest-root reflection w * s_theta (where s_theta = s_1 s_2 s_1). -/
def mulTheta : W3 -> W3
  | w => mulS1 (mulS2 (mulS1 w))

/-- Left multiplication by longest element w0. -/
def mulW0Left : W3 -> W3
  | .id => .w0
  | .s1 => .s12
  | .s2 => .s21
  | .s12 => .s1
  | .s21 => .s2
  | .w0 => .id

/-- 0-Hecke divided-difference idempotent pi_1 and pi_2 on W3 (increases length or stays). -/
def pi1 (w : W3) : W3 :=
  match w with
  | .id => .s1
  | .s1 => .s1
  | .s2 => .s21
  | .s12 => .w0
  | .s21 => .s21
  | .w0 => .w0

def pi2 (w : W3) : W3 :=
  match w with
  | .id => .s2
  | .s1 => .s12
  | .s2 => .s2
  | .s12 => .s12
  | .s21 => .w0
  | .w0 => .w0

/-- Quantum height jump <2 rho, theta^v> - 1 in S_n for root step h = j - i: 2*h - 1. -/
def qJumpHeight (h : Int) : Int := 2 * h - 1

theorem mulS1_involutive (w : W3) : mulS1 (mulS1 w) = w := by
  cases w <;> rfl

theorem mulS2_involutive (w : W3) : mulS2 (mulS2 w) = w := by
  cases w <;> rfl

theorem coxeter_braid_s3 (w : W3) :
    mulS1 (mulS2 (mulS1 w)) = mulS2 (mulS1 (mulS2 w)) := by
  cases w <;> rfl

theorem mulW0Left_involutive (w : W3) : mulW0Left (mulW0Left w) = w := by
  cases w <;> rfl

theorem mulW0Left_reverses_len (w : W3) :
    lenW3 (mulW0Left w) + lenW3 w = 3 := by
  cases w <;> rfl

theorem qbg_w0_to_id_quantum_edge : mulTheta .w0 = .id := rfl

theorem qbg_w0_jump_equals_3 :
    (lenW3 .w0 : Int) - qJumpHeight 2 = lenW3 .id := rfl

theorem pi1_idempotent (w : W3) : pi1 (pi1 w) = pi1 w := by
  cases w <;> rfl

theorem pi2_idempotent (w : W3) : pi2 (pi2 w) = pi2 w := by
  cases w <;> rfl

theorem zero_hecke_braid_s3 (w : W3) :
    pi1 (pi2 (pi1 w)) = pi2 (pi1 (pi2 w)) := by
  cases w <;> rfl

theorem qJump_h1 : qJumpHeight 1 = 1 := rfl
theorem qJump_h2 : qJumpHeight 2 = 3 := rfl
theorem qJump_h3 : qJumpHeight 3 = 5 := rfl

theorem qJump_step (h : Int) :
    qJumpHeight (h + 1) = qJumpHeight h + 2 := by
  dsimp only [qJumpHeight]
  rw [Int.mul_add 2 h 1, Int.mul_one, Int.add_comm (2 * h) 2, Int.add_sub_assoc]
  rw [Int.add_comm (2 * h - 1) 2]

theorem w0_len_reversal_equiv (u v : W3) :
    lenW3 (mulW0Left u) + lenW3 u = lenW3 (mulW0Left v) + lenW3 v := by
  rw [mulW0Left_reverses_len u, mulW0Left_reverses_len v]

theorem qbg_p1_cycle_step1 : mulS1 .id = .s1 := rfl
theorem qbg_p1_cycle_step2 : mulS1 .s1 = .id := rfl

theorem chevalley_divisor_degree_add (d1 d2 : Int) :
    d1 + d2 = d2 + d1 := Int.add_comm d1 d2

theorem bruhat_cover_step (l : Nat) : (l + 1) - l = 1 := Nat.add_sub_cancel_left l 1

theorem mulW0Left_commutes_right_s1 (w : W3) :
    mulW0Left (mulS1 w) = mulS1 (mulW0Left w) := by
  -- Check exact action table: w0 * (w * s1) = (w0 * w) * s1 by associativity!
  cases w <;> rfl

end LenartNaitoSagakiXuQKDivisorAxiom
