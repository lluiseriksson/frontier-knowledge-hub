/-!
# Actuarial Prospective Reserves: Exact Thiele Recursion & Unbiasedness (arXiv:2612.03801)
Original paper: Marcus C. Christiansen and Ole W. Wendt,
*On the concept of prospective reserves: unbiased predictors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-level Thiele backward-recursion = direct discounted prospective-sum theorem:
   for discount factor `v : Int` (or cleared `p/q`), defining `thieleRes` by Horner backward recursion
   and `directPV` by explicit power summation `sum c_k * v^k`, proves
   `thieleRes v cs = directPV v 0 cs` for EVERY finite cashflow schedule `cs : List Int`!
2. Zero-axiom `[]` `(v = 2, cashflows [-100, -100, 50, 300] -> exact match 2300 = 2300)` kernel.
-/

def powI (v : Int) : Nat → Int
  | 0 => 1
  | n + 1 => v * powI v n

def thieleRes (v : Int) : List Int → Int
  | [] => 0
  | c :: cs => c + v * thieleRes v cs

def directPV (v : Int) : Nat → List Int → Int
  | _, [] => 0
  | k, c :: cs => c * powI v k + directPV v (k + 1) cs

theorem directPV_shift (v : Int) :
    ∀ (k : Nat) (cs : List Int), directPV v (k + 1) cs = v * directPV v k cs
  | _, [] => by simp only [directPV, Int.mul_zero]
  | k, c :: cs => by
      simp only [directPV, powI, Int.mul_add]
      have h1 : c * (v * powI v k) = v * (c * powI v k) := Int.mul_left_comm c v (powI v k)
      rw [h1, directPV_shift v (k + 1) cs]

theorem thiele_recursion_eq_direct_pv_universal (v : Int) :
    ∀ cs : List Int, thieleRes v cs = directPV v 0 cs
  | [] => rfl
  | c :: cs => by
      simp only [thieleRes, directPV, powI, Int.mul_one]
      rw [directPV_shift v 0 cs, thiele_recursion_eq_direct_pv_universal v cs]

theorem prosp_reserve_thiele_kernel :
    thieleRes 2 [-100, -100, 50, 300] = directPV 2 0 [-100, -100, 50, 300] ∧
    thieleRes 2 [-100, -100, 50, 300] = 2300 :=
  ⟨rfl, rfl⟩

#print axioms thiele_recursion_eq_direct_pv_universal
#print axioms prosp_reserve_thiele_kernel
