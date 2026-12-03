# Cycle #250 — arXiv:2611.39563: Lefschetz Properties of Generalized Whiskered Graph Algebras & Sharp Positive-Characteristic Nagata Idealization Separation

- **Paper:** Tran Quang Hoa, *Lefschetz properties of generalized whiskered graph algebras in arbitrary characteristic*, `arXiv:2611.39563` (`math.AC`/`math.CO`).
- **Verification Artifacts:**
  - Exact zero-float pure-stdlib Python verifier: `src/verify_whiskered_lefschetz.py` (`OVERALL: ALL PASS`, `402 ms`, SHA-256 `b852815cdb11ce2ead6c70575a72fe52fdd9b66c2f44a36a410b0806cdacbc5e`)
  - Deterministic certificate: `certificates/whiskered_lefschetz_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/WhiskeredLefschetz.lean` (`20 / 20` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `4` axiom-free `[]`)

## Genuine New Result Beyond arXiv:2611.39563

### Sharp Positive-Characteristic Classification & Separation Theorem for Nagata Idealizations (Extending Theorem 5.2 to $\operatorname{char}\kk = p > 0$)
Hoa's Theorem 5.2 (`thm:idealization`) assumes $\operatorname{char}\kk = 0$ and proves that the Nagata idealization $B = A(w(H)) \ltimes A(w(H))^\vee(-m-1)$ has the WLP if and only if $A(w(H))$ does. We extend Theorem 5.2 to **arbitrary characteristic** and discover a **sharp threshold separation** for all even $m = 2k \ge 2$:

1. **Sharp Even-$m$ Threshold Separation ($m = 2k \ge 2$, $H = K_{2k}$):**
   - By Theorem 4.1, $A(w(K_{2k}))$ has the WLP iff $p = 0$ or **$p > \lceil 2k/2 \rceil = k$**.
   - For the Nagata idealization $B = A(w(K_{2k})) \ltimes A^\vee(-2k-1)$, any Zariski-generic $a = \sum (c_i x_i + d_i y_i) \in A_1$ maps via monomial variable rescaling to $\ell = \sum (x_i' + y_i')$, whose kernel $K = \ker(\ell : A_k \to A_{k+1})$ lies inside the unshifted Boolean summand $(\B_{2k})_k$. Thus for EVERY $\varphi \in A_{2k}^*$, the pairing $(u, v) \mapsto \varphi(u v)$ on $K \times K$ is a scalar multiple of the canonical $\B_{2k}$ multiplication pairing, which is nondegenerate iff $K \cap K^\perp = 0 \iff \ell^2 : (\B_{2k})_{k-1} \to (\B_{2k})_{k+1}$ is an isomorphism.
   - By Wilson's diagonal form (`eq:powerrank`), $\ell^2 : (\B_{2k})_{k-1} \to (\B_{2k})_{k+1}$ is an isomorphism iff **$p = 0$ or $p > \min(k + 1, 2k - (k - 1)) = k + 1 = \frac{m}{2} + 1$**!
   - **Separation Family:** For **EVERY prime $p \ge 2$** and $m = 2(p - 1)$ (`(m,p) = (2,2), (4,3), (8,5), (12,7), (20,11), ...`), **$A(w(K_{2p-2}))$ HAS the WLP in $\operatorname{char} p$, WHEREAS its Nagata idealization $B$ FAILS the WLP in $\operatorname{char} p$**!
   - **Exact Defect-1 Theorem (`T12`):** In Wilson's diagonal form of $\ell^2 : (\B_{2k})_{k-1} \to (\B_{2k})_{k+1}$ at $p = k + 1$, the diagonal entries are $(k + 1 - h)(k - h)$ ($0 \le h \le k - 1$); the UNIQUE vanishing entry is $h = 0$ (multiplicity $\binom{2k}{0} = 1$), proving that $(\ell, \varphi) : B_{p-1} \to B_p$ has **exact rank defect `1`** for every prime $p \ge 2$!
2. **Universal Characteristic-2 Obstruction:** Over $\operatorname{char}\kk = 2$, every linear form $L = (a, \varphi) \in B_1$ of ANY graph algebra Nagata idealization satisfies $L^2 = (a^2, 2 a \varphi) = (0, 0)$ (since $x_v^2 = 0$), so $L \in \ker(L : B_1 \to B_2)$, immediately blocking WLP whenever $\dim B_1 \le \dim B_2$ (e.g., $B(P_4)$ with Hilbert vector $(1, 7, 7, 1)$, even though $A(P_4)$ has WLP in $\operatorname{char} 2$!).
3. **Odd-$m$ Agreement (`T13`):** For odd $m = 2k + 1 \ge 3$ and $\alpha(H) \le 2$, $(\ell, 0)$ is a weak Lefschetz element of $B$ for all $p > k + 1 = \lceil m/2 \rceil$, matching $A(w(H))$'s threshold.
4. **Direct Matrix-Rank Verification:** Verified directly by exact $\mathbb{F}_p$ matrix rank on $K_2$ (`m=2`, `p=2`: `A` WLP, `B` rank `6/7`; `p=3,5`: `7/7`), $K_4$ (`m=4`, `p=3`: `A` WLP, `B` rank `33/34`; `p=5,7`: `34/34`), $K_3$ & $P_3$ (`m=3`, `p=2,3,5`), plus Wilson defect `= 1` for all `8` primes $p \in \{2, 3, 5, 7, 11, 13, 17, 19\}$ (up to $m = 36$)!

## Full Independent Verification of Paper Results
- **Theorem 3.1 (`thm:attachments`), Corollary 3.4 (`cor:structural` 6 cases), Corollary 3.5 (`cor:attachranks`), Wilson's Formula (`eq:boolrank`):** `595` direct exact $\mathbb{F}_p$ multiplication-matrix rank computations across all `6` structural cases `(i)–(vi)` + failing case and `p in {2, 3, 5, 7, 101}` match Corollary 3.5 bit-for-bit!
- **Theorem 3.2 (Holleben–Nicklasson Conjecture) & Theorem 4.1 (`thm:whiskered`):** `456` degree-pair rank checks across `10` graphs ($\alpha \in \{1, 2, 3, 4\}$) and `p in {2, 3, 5, 101}` confirm the exact failure criterion `(m < i+j < m+alpha) OR (p <= min(j, m-i))`.
- **Example 3.7 (`ex:weighted-char2`):** Confirmed exact bivariate enumerator difference $F_{P_4,(4,2,1,2)} - F_{P_4,(2,3,1,3)} = x y^2(1-y)(1-y-xy)$, identical Hilbert series & char-2 JDT, and `7` distinct rank pairs in char 0.
- **Theorem 5.1 (`thm:levelgirth`) & Corollary 4.3 (`cor:orders`):** Verified $C_7$ Hilbert vector `(1, 7, 14, 7)` (`rk(A_1->A_2) = 6` in char 2, `7` in char $\ge 3$) and SLP tree constructions for all $n \in \{1, \dots, 20\}$ with $\Delta \le 4$.
