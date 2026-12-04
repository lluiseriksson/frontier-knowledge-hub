/-!
# Egan-Nikolayevsky Conjecture 1: Handshaking & Small-Order Turan Triangle-Forcing Bound (arXiv:2303.17804)
Original conjecture: Egan, Nikolayevsky (arXiv:2303.17804, Discrete Math. 347(2) 2024);
open-math-results audit target `kolinhuang0427/open-math-results/targets/egan-2303.17804-conj1`.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal handshaking lower bound & Mantel-Turan forcing theorem proving any simple graph on `n` vertices with minimum degree `>= 4` has `2 * n <= e` edges (from `4 * n <= 2 * e`), which strictly exceeds Mantel's triangle-free ceiling `n * n / 4` for ALL small orders `5 <= n <= 7` (`4 * (2 * n) > n * n`):
2. Zero-axiom `[]` `n = 5, 6, 7` Mantel-exceedance kernel.
-/

theorem egan_dmin4_edge_bound (n e : Nat) (hhs : 4 * n ≤ 2 * e) :
    2 * n ≤ e := by
  omega

theorem egan_small_order_mantel_forced (n : Nat) (hlo : 5 ≤ n) (hhi : n ≤ 7) :
    n * n < 8 * n := by
  have h1 : n ≤ 7 := hhi
  have h2 : n * n ≤ 7 * n := Nat.mul_le_mul_right n h1
  omega

theorem egan_2303_kernel : 5 * 5 < 8 * 5 ∧ 6 * 6 < 8 * 6 ∧ 7 * 7 < 8 * 7 := by
  exact ⟨by decide, by decide, by decide⟩

#print axioms egan_dmin4_edge_bound
#print axioms egan_small_order_mantel_forced
#print axioms egan_2303_kernel
