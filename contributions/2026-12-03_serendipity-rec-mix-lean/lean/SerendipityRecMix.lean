/-!
# Serendipitous Sequential Recommendation Strict Interior Trade-Off Bound (arXiv:2612.03849)
Original paper: Hongxi Cui, Yijia Sun, Xuri Ge, Jiyuan Yang, Shiguang Wu, Zhumin Chen,
*Improving Sequential Recommendation through Reinforced Serendipitous Guidance from LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal interior-tradeoff theorem proving any strictly interior serendipity mix (`0 < a < d`) with distinct relevance/unexpectedness (`u < r`) strictly exceeds pure `u` and stays strictly below pure `r`:
2. Zero-axiom `[]` serendipity-mix kernel.
-/

theorem serendipity_strict_interior (a d u r : Nat)
    (ha : 0 < a) (had : a < d) (hur : u < r) :
    d * u < a * r + (d - a) * u ∧ a * r + (d - a) * u < d * r := by
  have h1 : d * u = a * u + (d - a) * u := by
    rw [← Nat.add_mul]
    have hs : a + (d - a) = d := by omega
    rw [hs]
  have h2 : d * r = a * r + (d - a) * r := by
    rw [← Nat.add_mul]
    have hs : a + (d - a) = d := by omega
    rw [hs]
  have s1 : a * u < a * r := Nat.mul_lt_mul_of_pos_left hur ha
  have s2 : (d - a) * u < (d - a) * r := Nat.mul_lt_mul_of_pos_left hur (by omega)
  exact ⟨by omega, by omega⟩

theorem serendipity_kernel : 5 * 2 < 3 * 4 + 2 * 2 ∧ 3 * 4 + 2 * 2 < 5 * 4 := by
  exact ⟨by decide, by decide⟩

#print axioms serendipity_strict_interior
#print axioms serendipity_kernel
