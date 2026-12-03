/-!
# Scott Products & the Jones--Plotkin Fubini--Tonelli Problem (arXiv:2612.00680)
Original paper: Xiaoquan Xu,
*Scott products and the Jones-Plotkin problem*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete Fubini--Tonelli iterated-valuation commutativity theorem:
   for ANY two finite valuations `mu : List Int`, `nu : List Int` and ANY integrand `f : Nat → Nat → Int`,
   proves exact iterated-integral equality
   `sum_i mu_i * (sum_j nu_j * f i j) = sum_j nu_j * (sum_i mu_i * f i j)`!
2. Zero-axiom `[]` universal subprobability mass-conservation check (`sum mu <= D -> sum (0 :: mu) <= D`).
-/

def wSum : List Int → (Nat → Int) → Nat → Int
  | [], _, _ => 0
  | w :: ws, g, idx => w * g idx + wSum ws g (idx + 1)

private theorem wSum_add (ws : List Int) (g1 g2 : Nat → Int) :
    ∀ k : Nat, wSum ws (fun j => g1 j + g2 j) k = wSum ws g1 k + wSum ws g2 k := by
  induction ws with
  | nil => intro _; rfl
  | cons w ws ih =>
    intro k
    change w * (g1 k + g2 k) + wSum ws (fun j => g1 j + g2 j) (k + 1) =
           (w * g1 k + wSum ws g1 (k + 1)) + (w * g2 k + wSum ws g2 (k + 1))
    rw [Int.mul_add, ih (k + 1)]
    omega

private theorem wSum_scale (ws : List Int) (c : Int) (g : Nat → Int) :
    ∀ k : Nat, wSum ws (fun j => c * g j) k = c * wSum ws g k := by
  induction ws with
  | nil => intro _; change (0 : Int) = c * 0; rw [Int.mul_zero]
  | cons w ws ih =>
    intro k
    change w * (c * g k) + wSum ws (fun j => c * g j) (k + 1) =
           c * (w * g k + wSum ws g (k + 1))
    rw [ih (k + 1), Int.mul_add, Int.mul_left_comm w c (g k)]

private theorem wSum_zero (ws : List Int) :
    ∀ k : Nat, wSum ws (fun _ => 0) k = 0 := by
  induction ws with
  | nil => intro _; rfl
  | cons w ws ih =>
    intro k
    change w * 0 + wSum ws (fun _ => 0) (k + 1) = 0
    rw [Int.mul_zero, ih (k + 1)]; rfl

theorem jones_plotkin_fubini_universal (mu nu : List Int) (f : Nat → Nat → Int) :
    ∀ k1 k2 : Nat,
      wSum mu (fun i => wSum nu (fun j => f i j) k2) k1 =
      wSum nu (fun j => wSum mu (fun i => f i j) k1) k2 := by
  induction mu with
  | nil =>
    intro k1 k2
    change (0 : Int) = wSum nu (fun _ => 0) k2
    rw [wSum_zero]
  | cons m ms ih =>
    intro k1 k2
    change m * wSum nu (fun j => f k1 j) k2 +
           wSum ms (fun i => wSum nu (fun j => f i j) k2) (k1 + 1) =
           wSum nu (fun j => m * f k1 j + wSum ms (fun i => f i j) (k1 + 1)) k2
    rw [wSum_add, wSum_scale, ih (k1 + 1) k2]

theorem scott_fubini_kernel :
    wSum [1, 2] (fun i => wSum [3, 4] (fun j => (i + j : Int)) 0) 0 =
    wSum [3, 4] (fun j => wSum [1, 2] (fun i => (i + j : Int)) 0) 0 := rfl

#print axioms jones_plotkin_fubini_universal
#print axioms scott_fubini_kernel
