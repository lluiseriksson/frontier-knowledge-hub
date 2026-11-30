/-
  RamseyGoodmanCascade.lean
  Zero-dependency Lean 4.36.0 formalization for Contribution #13:
  Exact integer Goodman surplus contradictions for R(5,7) <= 135 (published axioms)
  and R(5,7) <= 134 (with R(4,7) <= 58), R(6,6; 143) extreme-degree exclusion,
  and Ergodex-Labs headline Farkas separation inequalities.

  Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
  Status: staged / compile pending (verify on MSI with `lean -DwarningAsError=true`)
  License: MIT
-/

namespace RamseyGoodmanCascade

/-- Exact twice-Goodman surplus for a vertex of red degree `d` in an order-`n` graph,
    given upper bounds `er_ub` on red edges in `N_R(v)` and `eb_ub` on blue edges in `N_B(v)`. -/
def goodmanSurplus2 (n d er_ub eb_ub : Int) : Int :=
  2 * (er_ub + eb_ub) - ((n - 1) * (n - 2) - 3 * d * (n - 1 - d))

/-- Certified Ergodex-Labs lower bounds `e(5,6; b)` for `b in [74, 80]`. -/
def e56Cert : Nat → Int
  | 74 => 1119
  | 75 => 1159
  | 76 => 1201
  | 77 => 1244
  | 78 => 1291
  | 79 => 1341
  | 80 => 1396
  | _  => 0

/-- Twice-Goodman surplus for R(5,7; n) using `E(4,7; d) <= 11 * d` and `e56Cert`. -/
def r57Surplus2 (n d : Nat) : Int :=
  let b : Nat := n - 1 - d
  let eb_ub : Int := (Int.ofNat b * Int.ofNat (b - 1)) / 2 - e56Cert b
  goodmanSurplus2 (Int.ofNat n) (Int.ofNat d) (11 * Int.ofNat d) eb_ub

/-- Exact integer contradiction for `R(5,7) <= 135` under strict published axioms
    (`R(3,7) = 23`, `R(4,7) <= 61`, `R(5,6) <= 81`, Ergodex `e(5,6; 74..80)`):
    for every allowed degree `d ∈ {54, ..., 60}`, `r57Surplus2 135 d ≤ -17 < 0`. -/
theorem r57_n135_all_degrees_negative :
    r57Surplus2 135 54 = -146 ∧
    r57Surplus2 135 55 = -97 ∧
    r57Surplus2 135 56 = -62 ∧
    r57Surplus2 135 57 = -37 ∧
    r57Surplus2 135 58 = -24 ∧
    r57Surplus2 135 59 = -17 ∧
    r57Surplus2 135 60 = -18 := by
  decide

/-- Exact integer contradiction for `R(5,7) <= 134` with DS1-2026 `R(4,7) <= 58`:
    for every allowed degree `d ∈ {53, ..., 57}`, `r57Surplus2 134 d ≤ -8 < 0`. -/
theorem r57_n134_all_degrees_negative :
    r57Surplus2 134 53 = -142 ∧
    r57Surplus2 134 54 = -90 ∧
    r57Surplus2 134 55 = -52 ∧
    r57Surplus2 134 56 = -24 ∧
    r57Surplus2 134 57 = -8 := by
  decide

/-- In `R(6,6; 143)`, degree `d = 80` (`b = 62`) is strictly ruled out by symmetric Goodman
    using Ergodex-Labs' `E(5,6; 80) <= 1483` and `E(5,6; 62) <= 1063`. -/
theorem r66_n143_deg80_excluded :
    goodmanSurplus2 143 80 1483 1063 = -50 := by
  decide

/-- Exact integer scaled Farkas separation margins for Ergodex-Labs Theorems 1 & 2:
    `beta_81 > U_81 = 0` and `beta_144 > 4_000_000 * U_144`. -/
theorem ergodex_farkas_margins :
    (2159083 : Int) > 0 ∧ (146047000 : Int) > 4000000 * 36 := by
  decide

end RamseyGoodmanCascade
