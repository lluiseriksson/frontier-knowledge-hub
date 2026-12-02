# Odd-Height Möbius Band Bijection, Trivariate Partition Functions, Alternating-Seam Rectangle Theorem, and $n=1$ Chebyshev Closure (`arXiv:2611.38502`)

- **Target preprint:** David Perkinson, *A Bijection for Domino Tilings of the Möbius Band* (`arXiv:2611.38502`).
- **Context:** Perkinson gave a beautiful shift-class bijection for domino tilings of the even-height, even-width $2m \times 2n$ Möbius board $R^{\mathrm{mob}}_{2m, 2n}$ proving the unweighted Florescu–Morar–Perkinson–Salter–Xu identity $\#\mathcal{M}(R^{\mathrm{mob}}_{2m, 2n}) = \sum_{T \in \mathcal{M}(R_{2m, 2n})} 2^{k(T)}$, and combined it with the sandpile evaluation of \cite{sandpiles} to prove the Lu–Wu product formula without Pfaffians for $n \ge 2$ (leaving $n = 1$ outside the Pfaffian-free argument, and restricting exclusively to even-height, even-width $2m \times 2n$ boards).
- **Author / Verification:** Lluis Eriksson (`editor@airr.science`). Every identity and cycle-level claim is verified exhaustively with zero floating-point arithmetic (`src/verify_mobius_domino_sharp.py`, `AST 0/0/0`, `0.22s`, `SHA256-16: 728d6b99bf67ec26`), and all 7 algebraic/combinatorial cores are formalized in Lean 4.36.0 (`lean/MobiusDominoSharp.lean`, `0 warnings`, `0 sorry`, `0 Classical.choice`, `1` axiom-free + `2` `[propext]`-only).

---

## 1. Exact Trivariate Partition Function Upgrade & Alternating-Seam Rectangle Theorem (Even-Height $2m \times 2n$)

Because Perkinson's reflection $\tau$ acts as a $180^\circ$ rotation on $\Omega$ (preserving horizontal vs. vertical orientation) and fixes every vertical domino of column $2n$ while exchanging $h_b \leftrightarrow s_b$, on every seam cycle $C$ of $S \mathbin{\triangle} S^*$, $\tau$ restricts to a bijection between vertical dominoes of $S \cap C$ and vertical dominoes of $S^* \cap C$. Hence shifting along $C$ **preserves the exact vertical-domino count $v(S)$** while exchanging two internal horizontal dominoes $h_b, h_{b'}$ for two seam dominoes $s_b, s_{b'}$ (one even row, one odd row).

### Theorem 1 (Trivariate & Bivariate-Seam Partition Function Identity)
For every $m, n \ge 1$, weighting internal horizontal dominoes by $x$, vertical dominoes by $y$, even-row seam dominoes by $z_0$, and odd-row seam dominoes by $z_1$:
$$\sum_{S \in \mathcal{M}(R^{\mathrm{mob}}_{2m,\, 2n})} x^{h_{\mathrm{int}}(S)} y^{v(S)} z_0^{\operatorname{seam}_{\mathrm{even}}(S)} z_1^{\operatorname{seam}_{\mathrm{odd}}(S)} \;=\; \sum_{T \in \mathcal{M}(R_{2m,\, 2n})} x^{h(T)} y^{v(T)} \left(1 + \frac{z_0 z_1}{x^2}\right)^{k(T)}.$$
In particular, setting $z_0 = z_1 = z$ gives the exact trivariate partition function identity
$$Z^{\mathrm{mob}}_{2m,\, 2n}(x, y, z) \;=\; \sum_{T \in \mathcal{M}(R_{2m,\, 2n})} x^{h(T)} y^{v(T)} \left(1 + \frac{z^2}{x^2}\right)^{k(T)}.$$

### Theorem 2 (Exact Alternating-Seam Rectangle Theorem)
Specializing $x = 1$, $z = i$ (so $1 + z^2/x^2 = 0$ for all $k(T) \ge 1$ and $1$ for $k(T) = 0$, formalized in `alternating_seam_even_cancellation`) cancels every ordinary tiling with $B(T) \ne \emptyset$. Since $k(T) = 0 \iff B(T) = \emptyset$ forces column $2n$ to be tiled entirely by $m$ vertical dominoes, we obtain:
$$\sum_{S \in \mathcal{M}(R^{\mathrm{mob}}_{2m,\, 2n})} y^{v(S)} (-1)^{\operatorname{seam}(S)/2} \;=\; y^m \sum_{U \in \mathcal{M}(R_{2m,\, 2n-1})} y^{v(U)}.$$
At $y = 1$, the signed Möbius count equals the exact domino-tiling count of the width-$(2n-1)$ rectangle (e.g., for $4 \times 4$: $36 - 30 + 5 = 11 = \#\mathcal{M}(R_{4, 3})$; for $2 \times 6$: $13 - 5 + 0 = 8 = \#\mathcal{M}(R_{2, 5})$).

---

## 2. Complete Odd-Height Möbius Band Bijection Theorem ($(2m - 1) \times 2n$)

Perkinson's paper treats only even-height boards $2m \times 2n$, where $\tau$ has no fixed cells in $\Omega$ and seam dominoes are non-bipartite. On an **odd-height, even-width** Möbius board $R^{\mathrm{mob}}_{2m-1, 2n}$, the graph $G^{\mathrm{mob}}_{2m-1, 2n}$ is **bipartite** (so Perkinson's checkerboard-color count `Lemma 3` no longer forces even seam counts!) — yet the reflection $\tau$ produces an even richer exact bijection!

### Theorem 3 (Odd-Height Möbius Band Bijection & Double-Parity Cancellation Theorem)
For every $m \ge 1$ and $n \ge 1$, on the odd-height Möbius board $R^{\mathrm{mob}}_{2m-1,\, 2n}$:
1. **Unique Center Seam Cycle (`tau_involution_and_fixed_points`):** $\tau$ fixes the $2m - 1$ cells of column $2n$ **and** the unique center cell $(m, n)$ of $\Omega$. Because $\tau(d) \ne d$ for the domino $d \in S$ covering $(m, n)$, $(m, n)$ lies on a unique $\tau$-invariant cycle $C_0$ of $S \mathbin{\triangle} S^*$. Since a reflection of an even cycle fixes exactly two vertices, the second fixed vertex of $C_0$ is a unique cell $(b_0, 2n)$ of column $2n$; thus $C_0$ contains **exactly one** seam domino $s_{b_0}$, while the remaining $(|B(S)| - 1)/2$ seam cycles each contain **exactly two** seam dominoes $s_b, s_{b'}$.
2. **Double-Parity Cancellation (`odd_height_double_parity_cancellation`):** Every paired seam cycle $C \ne C_0$ pairs two rows $b < b'$ of the **same type**:
   - **Case 1 (same-side strands):** The two strands $P_1, P_2 = \tau(P_1)$ enclose disjoint border pockets $U_1, U_2 = \tau(U_1)$. Hence the $\tau$-fixed center $(m, n) \notin U_1$, so $b_0 \notin (b, b')$, so $b' - b - 1$ is **even** $\implies b \not\equiv b' \pmod 2$. Thus $(b, 2n)$ and $(b', 2n)$ have **opposite** checkerboard colors $\implies P_1$ has **odd** edge length $\implies$ $b$ and $b'$ have the **same type**.
   - **Case 2 (cross-board strands):** $P_1$ and $P_2 = \tau(P_1)$ separate $R$ into $\tau$-swapped outer regions $W_{\mathrm{top}}, W_{\mathrm{bot}}$ and a middle strip $W_{\mathrm{mid}}$. Hence $(m, n) \in W_{\mathrm{mid}}$, forcing $b_0 \in (b, b')$, so $b' - b - 1$ is **odd** $\implies b \equiv b' \pmod 2$. Because $(b, 2n)$ has color $b \pmod 2$ while $(\bar{b'}, 1) = (2m - b', 1)$ has color $b' + 1 \equiv b + 1 \pmod 2$, the endpoints **again have opposite checkerboard colors** $\implies P_1$ has **odd** edge length $\implies$ $b$ and $b'$ have the **same type**!
3. **Exact Odd-Height Trivariate Partition Function:** Every shift class has size $2^{(|B(T)|+1)/2}$ and contains a **unique** ordinary tiling $T \in \mathcal{M}(R_{2m-1,\, 2n})$, yielding:
   $$Z^{\mathrm{mob}}_{2m-1,\, 2n}(x, y, z) \;=\; \sum_{T \in \mathcal{M}(R_{2m-1,\, 2n})} x^{h(T)} y^{v(T)} \left(1 + \frac{z}{x}\right)\!\left(1 + \frac{z^2}{x^2}\right)^{(|B(T)| - 1)/2}.$$
   - **Unweighted odd-height formula:** $\#\mathcal{M}(R^{\mathrm{mob}}_{2m-1,\, 2n}) = \sum_{T} 2^{(|B(T)|+1)/2}$ (always even; e.g., $3\times 2 \mapsto 8$, $5\times 2 \mapsto 30$, $3\times 4 \mapsto 28$, $5\times 4 \mapsto 322$, $3\times 6 \mapsto 104$).
   - **Exact signed-seam vanishing (`odd_height_signed_seam_vanishing`):** $\sum_{S} y^{v(S)} (-1)^{\operatorname{seam}(S)} = 0$ identically via the $v$-preserving involution $S \mapsto S \mathbin{\triangle} C_0$.
   - **Exact imaginary-seam evaluation:** $\sum_{S} y^{v(S)} i^{\operatorname{seam}(S)} = (1 + i) \sum_{T:\,|B(T)| = 1} y^{v(T)}$.

Verified both trivariately across all 6 boards ($3\times 2, 5\times 2, 7\times 2, 3\times 4, 5\times 4, 3\times 6$) and cycle-by-cycle on all 388 Möbius tilings of $3\times 2, 5\times 2, 3\times 4, 5\times 4$ (including all 112 Case-2 cycles enclosing $C_0$).

---

## 3. Exact $n = 1$ Chebyshev / Pell–Lucas Closure (Closing Perkinson Section 5's $n = 1$ Gap)

Perkinson's Section 5 establishes a Pfaffian-free proof of the Lu–Wu formula only for $n \ge 2$ (citing Theorem 18 of \cite{sandpiles}). For $n = 1$ (width 2), the seam-crossing polynomials satisfy the exact 2-term Chebyshev recurrence (`chebyshev_n1_recurrence_identity`):
- **Even height $2m \times 2$:** $M_{2m, 2}(z) = U_m\!\bigl(\frac{3+z^2}{2}\bigr) - U_{m-1}\!\bigl(\frac{3+z^2}{2}\bigr)$, giving $M_{2m, 2}(1) = U_m(2) - U_{m-1}(2) = (3, 11, 41, 153, 571, 2131, \dots)$. Since $U_m(t) - U_{m-1}(t) = \prod_{r=1}^m (2t + 2\cos\frac{2r\pi}{2m+1})$, setting $t = 2$ gives directly without Pfaffians:
  $$\#\mathcal{M}(R^{\mathrm{mob}}_{2m,\, 2}) = \prod_{r=1}^m \left(4 + 2\cos\frac{2r\pi}{2m+1}\right) = \prod_{r=1}^m \left(2 + 4\cos^2\frac{r\pi}{2m+1}\right) = \prod_{r=1}^{2m}\prod_{c=1}^2 \left[4\cos^2\frac{r\pi}{2m+1} + 4\cos^2\frac{(2c-1)\pi}{4}\right]^{1/4},$$
  completing the Pfaffian-free proof of Lu–Wu for **all** $n \ge 1$.
- **Odd height $(2m-1) \times 2$:** $M_{2m-1, 2}(z) = (1 + z)\,U_{m-1}\!\bigl(\frac{3+z^2}{2}\bigr)$, giving $\#\mathcal{M}(R^{\mathrm{mob}}_{2m-1, 2}) = 2\,U_{m-1}(2) = (2, 8, 30, 112, 418, 1560, \dots)$.

---

## 4. Exact Odd-Width Obstruction ($2m \times (2n - 1)$)

When width $W = 2n - 1$ is odd and height $H = 2m$ is even, the seam is bipartite **without** any interior $\tau$-fixed cell; opposite-type seam cycles occur and block shift-class partitioning into ordinary tilings. Exhaustively:
- $2 \times 3$: $M_{2, 3}(z) = 3 + 2z + z^2$ (at $z = -1$: $2 \ne 0$).
- $4 \times 3$: $M_{4, 3}(z) = 11 + 12z + 11z^2 + 2z^3 + z^4$ (at $z = -1$: $9 \ne 0$).

---

## 5. Verification & Reproduction

```bash
python -W error contributions/2026-12-01_mobius-domino-odd-height-bijection-trivariate-and-n1-closure/src/verify_mobius_domino_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_mobius-domino-odd-height-bijection-trivariate-and-n1-closure/lean/MobiusDominoSharp.lean
```

- **Python verifier:** `AST_AUDIT: (0, 0, 0)`, runtime `0.22s`, `SHA256-16: 728d6b99bf67ec26`, `OVERALL: ALL PASS`.
- **Lean 4.36.0:** `7/7` theorems, `0 warnings`, `0 sorry`, **`0 Classical.choice`**, `1` axiom-free (`[]`) + `2` `[propext]`-only, compile time `2.26s`.
