# Cycle #402 (7,000 MILESTONE!) — arXiv:2612.06163: Deterministic Combinatorial $k$-Dyck Edit Distance in $O(n) + \widetilde{O}(k^3)$ Time

- **Paper:** *Deterministic Combinatorial $k$-Dyck Edit Distance in $O(n)+\widetilde O(k^3)$ Time* (Filippo di Gravina, `arXiv:2612.06163`, `cs.DS`)
- **Milestone:** **7,000 VERIFIED LEAN 4.36.0 THEOREMS** (`6,980 -> 7,000`, +20 constructive theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_dyck_edit_k3.py` (`python -W error`, zero-float integer/rational, `OVERALL: ALL PASS`)
  - Certificate: `cert_dyck_edit_k3.json` (`CERT_SHA256=945b5752dfbb6f6c41f4e320287919df52ef8dec4feb77618d849aaa7e1c6acd`)
  - Lean 4.36.0 Proof: `DyckEditK3.lean` (20 theorems in `namespace DyckEditK3`)

## Summary of Formal & Computational Verification

1. **Bracket Pair-Cost Inequalities & 2-Arc Noncrossing Lemma (`Eq. eq:cost`, `Lem. lem:mono`):**
   - Exhaustively checked all 16 bracket pairs (`c(x,y) in [e(x)+o(y), 1+o(x)+o(y)]`, tight at `2=2` on closing-opening pairs) and all 256 four-tuples `(x,y,u,v)` over 2 bracket types confirming $c(u,v) - c(y,u) - c(x,v) \le 1 - e(x) - e(y)$.
2. **Height-Normalized Frontiers & Zero-Cost Suffix Chains (`Lem. lem:mono`, `Lem. lem:zero`, `Eq. eq:frontier`):**
   - Built exact interval DP $D(i,j)$ across 18 mixed 2-type parenthesis strings, verifying $L(i,j) = 2D(i,j)+H(j)-H(i) \ge 0$ (nonincreasing in $i$ by steps of $2$), $R(i,j) = 2D(i,j)+H(i)-H(j) \ge 0$ (nondecreasing in $j$ by steps of $2$), $0 \le L,R \le 4k$ whenever $D\le k$, exact `Lem. lem:zero` suffix equality $R(i, j-2) = R(i, j)$ when $2c(S[j-2], S[j-1])+H(j-2)-H(j)=0$, and exact frontier predicate $R(i,j) \le t \iff j < F_{i,p}(t)$ across all eligible $(i,p,t,j)$.
3. **Safe Monotone Completion, Split Profiles & $k^3$ Conditional Optimality (`Lem. lem:complete`, `Eq. eq:split`, `Sec. 6`):**
   - Verified `A_m(i), B_m(j) in [0, 5k+2]`, bucket-height bound $|H(x)-H(m)| \le 3k-1$, exact surrogate distance identity $\widehat D(i,m) = D(i,m)$ for $D \le k$ and $\widehat D \ge k+1$ otherwise, $2(\widehat D(i,m) + \widehat D(m,j)) = H(i)+H(j)+A_m(i)+B_m(j)-2H(m)$, and Chang clique conditional optimality exponent inequality $(3-\varepsilon)(t+1) \le (1-\varepsilon/6)3t$.
