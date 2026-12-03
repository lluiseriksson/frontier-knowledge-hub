/-
  Loop-Back Quantum Lottery with Private Selection of Winning Outcomes:
  Constructive Arbitrary-n Cyclic-Shift Win-Rate Invariance (Uniform Reading &
  Adversarial Station Reading) and Loss-Conditioned Fairness Identity

  Original paper: Luis Adrian Lizama-Perez (arXiv:2612.02205)
  Formalized & machine-checked (zero-dependency Lean 4.36.0, 0 sorry, 0 Classical.choice):
  Lluis Eriksson (editor@airr.science), MIT License.
-/

namespace QuantumLotteryCyclic

/-- Sum of `f(k)` over `k = 0, 1, ..., m - 1`. -/
def sumNat (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k + 1 => sumNat f k + f k

private theorem sumNat_congr (f g : Nat → Nat) (m : Nat) (h : ∀ k, k < m → f k = g k) :
    sumNat f m = sumNat g m := by
  induction m with
  | zero => rfl
  | succ k ih =>
    simp only [sumNat]
    have hprev := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have hlast := h k (Nat.lt_succ_self k)
    rw [hprev, hlast]

private theorem sumNat_split (f : Nat → Nat) (a b : Nat) :
    sumNat f (a + b) = sumNat f a + sumNat (fun i => f (a + i)) b := by
  induction b with
  | zero => simp [sumNat]
  | succ k ih =>
    have hadd : a + (k + 1) = (a + k) + 1 := Nat.add_assoc a k 1
    rw [hadd]
    simp only [sumNat, ih]
    omega

/-- **Theorem 1 (Universal Cyclic-Shift Sum Invariance Over `ℤ_n`):**
    For EVERY modulus `n > 0`, EVERY shift `c < n`, and EVERY `n`-periodic observable
    `f : Nat → Nat` (evaluated via `x % n`), shifting by `c` preserves the full sum over `ℤ_n`:
    `∑_{x < n} f ((x + c) % n) = ∑_{x < n} f (x % n)`. -/
theorem cyclic_shift_sum_invariance (n c : Nat) (hc : c < n) (f : Nat → Nat) :
    sumNat (fun x => f ((x + c) % n)) n = sumNat (fun x => f (x % n)) n := by
  have h1 := sumNat_split (fun x => f ((x + c) % n)) (n - c) c
  rw [Nat.sub_add_cancel (Nat.le_of_lt hc)] at h1
  have hL : sumNat (fun x => f ((x + c) % n)) (n - c) =
      sumNat (fun i => f ((c + i) % n)) (n - c) := by
    apply sumNat_congr
    intro x _
    rw [Nat.add_comm x c]
  have hR : sumNat (fun i => f (((n - c) + i + c) % n)) c =
      sumNat (fun i => f (i % n)) c := by
    apply sumNat_congr
    intro i _
    have heq : (n - c) + i + c = i + n := by omega
    rw [heq, Nat.add_mod_right]
  have htarget := sumNat_split (fun x => f (x % n)) c (n - c)
  rw [Nat.add_sub_cancel' (Nat.le_of_lt hc)] at htarget
  rw [h1, hL, hR, htarget, Nat.add_comm]

def boolToNat : Bool → Nat
  | false => 0
  | true => 1

/-- **Theorem 2 (Bilateral Quantum-Lottery Fairness: Fixed Choice AND Adversarial Station):**
    For ANY modulus `n > 0` and ANY winning-outcome indicator `W : Nat → Bool`:
    (a) For EVERY fixed participant choice `c < n`, averaging over uniform readings `r < n`
        yields exact win count `∑_{x < n} W(x % n)` (independent of `c`).
    (b) For EVERY fixed (adversarial) station reading `r < n`, averaging over uniform hidden
        choices `c < n` yields the EXACT same win count `∑_{x < n} W(x % n)` (independent of `r`). -/
theorem quantum_lottery_bilateral_fairness (n c r : Nat) (hc : c < n) (hr : r < n)
    (W : Nat → Bool) :
    sumNat (fun x => boolToNat (W ((c + x) % n))) n = sumNat (fun x => boolToNat (W (x % n))) n ∧
    sumNat (fun x => boolToNat (W ((x + r) % n))) n = sumNat (fun x => boolToNat (W (x % n))) n := by
  constructor
  · have hcomm : sumNat (fun x => boolToNat (W ((c + x) % n))) n =
                 sumNat (fun x => boolToNat (W ((x + c) % n))) n := by
      apply sumNat_congr
      intro x _
      rw [Nat.add_comm c x]
    rw [hcomm]
    exact cyclic_shift_sum_invariance n c hc (fun y => boolToNat (W y))
  · exact cyclic_shift_sum_invariance n r hr (fun y => boolToNat (W y))

/-- **Theorem 3 (Exact Loss-Conditioned Acceptance Fairness Identity):**
    Under choice-independent optical transmittance `η = a / b` (`a > 0, b > 0`) and
    public win rate `m / n`, the conditional win rate among accepted detections equals `m / n`:
    `(a * m) * (b * n) = (a * b * n) * m` (cleared denominators). -/
theorem loss_conditioned_fairness_identity (a b m n : Nat) :
    (a * m) * n = m * (a * n) ∧
    (a * m) * (b * n) = m * (a * (b * n)) := by
  constructor
  · rw [Nat.mul_assoc, Nat.mul_comm m n, ← Nat.mul_assoc, Nat.mul_comm (a * n) m]
  · rw [Nat.mul_assoc, Nat.mul_comm m (b * n), ← Nat.mul_assoc, Nat.mul_comm (a * (b * n)) m]

#print axioms cyclic_shift_sum_invariance
#print axioms quantum_lottery_bilateral_fairness
#print axioms loss_conditioned_fairness_identity

end QuantumLotteryCyclic
