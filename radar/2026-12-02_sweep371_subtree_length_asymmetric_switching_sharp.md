# Radar Sweep #371 — `arXiv:2612.02091` (Fangyuan Lin)

- **Paper:** Fangyuan Lin, *What random subtree lengths reveal about trees*, `arXiv:2612.02091`.
- **Contribution:** [NOTE.md](../contributions/2026-12-02_subtree_length_asymmetric_switching_sharp/NOTE.md) (Contrib #353, `OPP-2026-12-02-399`).
- **Key Results:**
  1. **Master Asymmetric Switching (+88.56% Universal Sharpening of Theorem E(c) & E(b)):** Non-associative card-algebra identity F_X - F_Y = 4((p*c)*(q*d) - (p*d)*(q*c)) + dyadic spectrum M(j,a) = 2^(j+2)(2^j+3a), T(j,a)+1 = 5(2^j+a) proves R^(m)(n) > (5*sqrt(2)/3)*sqrt(n) - 6 (9*(R^(m)(n)+6)^2 > 50*n, +88.56% over Lin's 5/4) and r_triv(n) >= (4/(3*sqrt(3)))*sqrt(n) - 3 (27*(r_triv(n)+3)^2 >= 16*n, +88.56% over Lin's 1/sqrt(6)); exact R^(m)(4..15) = 4,4,4,4,5,6,6,6,6,6,7,7; exact unique minimum s_0=2 rooted binary pair at m=15 across all 8,854 trees m=6..15.
  2. **Order>=3 Substitution Obstruction (M<=9 & B_8):** 0 cancellations across all 86 rooted binary trees M=6..9 (all 2^M colorings); kernel-certified Aut(B_8) orbit injectivity on 4 degree<=2 invariants.
  3. **Diameter-4 Minima, Ideal PTE & 3.85x Remark Sharpening:** Exact n_min(2)=12 (vs 14), n_min(3)=22 (vs 32); shifted ideal PTE witnesses beating (r+5)*2^(r-1) at r=4,5,7,8 (216 vs 768 at r=7, 3.56x); Remark rem:prefix-bounds constant raised from sqrt(ln 2) = 0.8326 to 2*sqrt(pi)*(2/3)^(1/4) = 3.2032 (3.85x).
  4. **Open Question (3) Partial Positive Resolution:** Every diameter-4 reduced tree is uniquely reconstructed from supp(L_T) alone via M_r(T) = sum_{i<=r} m_i; caterpillar forward/backward jumps recover {P_d, S_d} for all d.
- **Verification:** Pure-stdlib zero-float Python (`OVERALL: ALL PASS`, SHA-256 `1eb258061e36a4af`) + Lean 4.36.0 `20/20` (`-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`, 9 axiom-free).
