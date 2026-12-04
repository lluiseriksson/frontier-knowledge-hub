/-!
# HGAT Hop-Wise Graph Attention 3-Hop Convex-Aggregation Bound (arXiv:2612.05389)
Original paper: Abdullah Al Thaki, Syed Mumtahin Mahmud, Md Mahmudur Rahman, Md. Mosaddek Khan,
*HGAT: Addressing Node Integration Skewness in Graph Neural Networks Using Hop-Wise Attention*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hop-Wise Attention Normalization proving 1-hop `a1`, 2-hop `a2`, and 3-hop `a3` attention weights (`a1 + a2 + a3 = den`) over features capped by `mCap` (`h1 <= mCap`, `h2 <= mCap`, `h3 <= mCap`) keep aggregated representation bounded `a1 * h1 + a2 * h2 + a3 * h3 <= den * mCap`:
2. Zero-axiom `[]` `(a = (50,30,20), h = (8,6,4), mCap = 10)` HGAT kernel.
-/

theorem hgat_hop_skew (a1 a2 a3 den h1 h2 h3 mCap : Nat)
    (hSimp : a1 + a2 + a3 = den)
    (hb1 : h1 ≤ mCap) (hb2 : h2 ≤ mCap) (hb3 : h3 ≤ mCap) :
    a1 * h1 + a2 * h2 + a3 * h3 ≤ den * mCap := by
  have hD : den * mCap = a1 * mCap + a2 * mCap + a3 * mCap := by
    rw [← hSimp, Nat.add_mul, Nat.add_mul]
  have m1 : a1 * h1 ≤ a1 * mCap := Nat.mul_le_mul_left a1 hb1
  have m2 : a2 * h2 ≤ a2 * mCap := Nat.mul_le_mul_left a2 hb2
  have m3 : a3 * h3 ≤ a3 * mCap := Nat.mul_le_mul_left a3 hb3
  omega

theorem hgat_hop_kernel : 50 * 8 + 30 * 6 + 20 * 4 ≤ 100 * 10 := by
  decide

#print axioms hgat_hop_skew
#print axioms hgat_hop_kernel
