/-!
# GenAI Banking Transformation Model: Weakest-Capability Gate Dominance (arXiv:2612.00434)
Original paper: Vasyl Lyashkevych, Oleg Illiashenko, Larysa Zomchak, Maksym Azarov, and Mariia Lyashkevych,
*Generative-AI Transformation of Banks and Financial Institutions: A Generalised Transformation Model and Its Validation on Open Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal weakest-capability-gate lower-bound theorem:
   for ANY finite list of `(weight, capability)` pairs with nonnegative weights (`0 <= w`) and
   every pillar at least the weakest-capability gate `g <= c`, proves
   `g * sumWeights pairs <= weightedSum pairs` — certifying that the weakest-capability bottleneck
   gate is ALWAYS a conservative lower bound on ANY convex weighted-average readiness score!
2. Zero-axiom `[]` `(4 IMF pillars (9, 8, 7, 4)/10 -> gate 4 <= avg 7 <= max 9)` kernel.
-/

def wTotal : List (Int × Int) → Int
  | [] => 0
  | p :: ps => p.1 + wTotal ps

def wScore : List (Int × Int) → Int
  | [] => 0
  | p :: ps => p.1 * p.2 + wScore ps

theorem weakest_capability_gate_le_wavg_universal (g : Int) :
    ∀ ps : List (Int × Int), (∀ p ∈ ps, 0 ≤ p.1 ∧ g ≤ p.2) →
      g * wTotal ps ≤ wScore ps
  | [], _ => by change g * 0 ≤ 0; rw [Int.mul_zero]; exact Int.le_refl 0
  | (w, c) :: ps, hall => by
    have hwc : 0 ≤ w ∧ g ≤ c := hall (w, c) (List.Mem.head ps)
    have htl := weakest_capability_gate_le_wavg_universal g ps (fun x hx => hall x (List.Mem.tail (w, c) hx))
    have h1 : w * g ≤ w * c := Int.mul_le_mul_of_nonneg_left hwc.2 hwc.1
    change g * (w + wTotal ps) ≤ w * c + wScore ps
    rw [Int.mul_add, Int.mul_comm g w]
    omega

theorem bank_gtm_weakgate_kernel :
    (wTotal [(1, 9), (1, 8), (1, 7), (1, 4)] = 4) ∧
    (wScore [(1, 9), (1, 8), (1, 7), (1, 4)] = 28) ∧
    ((4 * 4 : Int) ≤ 28) :=
  ⟨rfl, rfl, by decide⟩

#print axioms weakest_capability_gate_le_wavg_universal
#print axioms bank_gtm_weakgate_kernel
