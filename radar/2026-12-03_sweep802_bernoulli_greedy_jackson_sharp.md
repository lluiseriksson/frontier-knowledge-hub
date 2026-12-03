# Sweep #802 — Log-Free $O(n^{3/4})$ Jackson-Kernel Bound, $4\times$–$5.86\times$ Lower-Bound Sharpening & Exact Greedy $B_2$ Dynamics (`arXiv:2612.03754`)

- **Paper:** Köksal Berkay Denktaş, *"Logarithmic growth of Bernoulli energy for greedy sequences on the circle"*, `arXiv:2612.03754` (`math.NT`).
- **Contribution:** `contributions/2026-12-03_bernoulli_greedy_jackson_sharp/` (Contrib #774, `OPP-2026-12-03-825`, `LEM-2026-12-03-14782`).
- **Key Breakthroughs:**
  1. **Log-Free $O(n^{3/4})$ Improvement of Prop. 6.1 (Removes $\ln n$!):** Replacing the Fejér kernel with the nonnegative Jackson kernel $K_M(t) = A_M^{-1}(\sin\pi M t / \sin\pi t)^4$ yields exact deficit $1 - v_1 = 3/(2M^2+1)$, exact 2nd moment $\sum v_k k^2 = M^3(M^2-1)/(2(2M^2+1)) < M^3/4$, and log-free drift $r_M < 7b/M$ (cancelling $k^2$ in $c_k \le b/k^2$), tightening Prop. 6.1 from $O(n^{3/4}\ln n)$ to **$O(n^{3/4})$** (and $\|P_n^f\|_\infty = O(n^{3/8})$)!
  2. **$4\times$–$5.86\times$ Sharpening of Prop. 1.6:** Retaining $(1 - k/L)$ via weighted AM–GM $x^s(1-x) \le s^s/(s+1)^{s+1}$ improves $E_n(f_s) \ge 2^{-s-1} n^{2-s}$ by $> 4\times$ for every $s \in (1, 2)$ and by $5.86\times$ at $s = 3/2$ (with zero-calculus factorization $108 - 3125 x^3(1-x)^2 = (5x-3)^2(12+40x+100x^2-125x^3)$).
  3. **Exact Zero-Float Rational Greedy $B_2$ Dynamics:** Verified $E_{2^k} = 1/6$ ($k=0..6$), Chaix–Faure peaks ($1/6, 1/4, 7/24, 17/48, 13/32, 89/192$), Fig. 1 $x_3 = 1/15$, and Cor. 1.5 chordal telescoping.
- **Verification:** `verify_bernoulli_greedy_jackson_sharp.py` (`OVERALL: ALL PASS`, `3,764 ms`, 0 floats, SHA-256 `baa3d15d9c4a4e38795fc70d244d5a7cc144fd900d3a49d50fdd28b940ec019d`) + `BernoulliGreedyJacksonSharp.lean` (20/20 theorems, Lean 4.36.0 `-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`).
