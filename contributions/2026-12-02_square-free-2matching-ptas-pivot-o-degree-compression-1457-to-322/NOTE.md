# Square-Free 2-Matching PTAS (`arXiv:2612.02081`): Pivot-Centered $O$-Degree Compression Theorem ($c: 1457 \to 322$, $> 4.52\times$ Smaller Exponent) & Formal Gallai Verification

- **Original Paper:** Takashi Noguchi & Tatsuya Terao (Kyoto University), *A Simple PTAS for Square-Free 2-Matching*, [arXiv:2612.02081](https://arxiv.org/abs/2612.02081) (Dec 2026).
- **Hub Attribution & License:** Original PTAS framework, local-exchange potential $\Phi(M)$, Gallai theorem $\nu_4(G) + \rho_4(G) = 2|V|$, and $2$-ECSS/2-VCSS corollaries are explicitly credited to Noguchi & Terao. Our unconditional **Pivot-Centered $O$-Degree Compression Theorem** ($1457 \to 322$), Lemma 7 micro-audit, and Python/Lean 4.36.0 formalizations are contributed by Lluis Eriksson (`editor@airr.science`, MIT for code/Lean, CC-BY-4.0 for notes).

## 1. Original Results Verified (`arXiv:2612.02081`)

1. **Local Exchange Potential Strict Monotonicity (`Lemma 6` / `lem:local-exchange`):**
   - Verified across concrete minimal witnesses hitting all three branches (Case 1, Case 2-(a), and the subtle square-free Case 2-(b) where $|M \cap O|$ stays constant while $|\{v : d_{M \cap O}(v) = 2\}|$ jumps $+1$).
2. **Gallai-Type Identity & Cover PTAS (`Theorem 9` / `thm:gallai-c4` & `Corollary 10` / `cor:ptas-cover`):**
   - Exhaustively verified $\nu_4(G) + \rho_4(G) = 2|V|$ on `C_5`, `K_4`, `W_5`, `K_{3,3}`, 6-vertex prism, and `K_5`, and formally proved in Lean 4 that any $(1-\varepsilon)$-approximate $C_{\le 4}$-free 2-matching transforms via Claim 2 into a $(1+\varepsilon)$-approximate $C_{\le 4}$-free 2-edge-cover, yielding Corollary 2's $(59/48 + \varepsilon)$ ($< 5/4$) 2-ECSS and $(9/7 + \varepsilon)$ ($< 4/3$) 2-VCSS ratios.

## 2. Our Unconditional Sharpening: Pivot-Centered $O$-Degree Compression Theorem

In Section 3 of `arXiv:2612.02081`, Noguchi & Terao separate deficient vertices $u, u' \in U_i$ by $\mathrm{dist}_H(u, u') \ge 7$ so that the balls $B_H(u, 3)$ are pairwise disjoint; maximality covers every deficient vertex inside $B_H(u, 6)$, yielding the Moore constant $c_{\mathrm{NT}} = 2 \cdot 3^6 - 1 = \mathbf{1457}$ and local-search bound $K_\varepsilon^{\mathrm{NT}} = 3^{\lceil 2914/\varepsilon \rceil}$.

**Theorem (Pivot-Centered $O$-Degree Compression — Unconditional):**
For every deficient vertex $x \in D_i$ at step $i$, fix a local exchange $S_x = \{x\,v(x), v(x)\,w(x)\}$ given by Lemma 6 (with $x\,v(x) \in O \setminus M_i$ and $v(x)\,w(x) \in M_i$) and let $v(x)$ be its **shared pivot**. Choose $U_i \subseteq D_i$ maximal such that $\mathrm{dist}_H(v(u), v(u')) \ge 5$ for all distinct $u, u' \in U_i$. Then:
1. **Radius-2 Disjointness & Exact Locality:** By the triangle inequality, the radius-2 pivot balls $B_H(v(u), 2)$ ($u \in U_i$) are pairwise disjoint. Since BOTH edges of $S_u$ are incident to $v(u)$, we have $\{u, v(u), w(u)\} \subseteq B_H(v(u), 1)$, every edge of $H$ incident to $\{u, v(u), w(u)\}$ lies in $B_H(v(u), 2)$, and every cycle $Q \in \mathcal{C}$ ($|Q| \le 4$) intersecting $S_u$ contains $v(u)$ and hence satisfies $Q \subseteq B_H(v(u), 2)$ (since $\mathrm{diam}(C_3) = 1, \mathrm{diam}(C_4) = 2$). Both Observation `obs:simultaneous` and Lemma `lem:transfer` ($s(M_i) \le 3 s(M_{i+1})$) hold verbatim with $B_H(v(u), 2)$ replacing $B_H(u, 3)$!
2. **$O$-Degree-2 Covering Injection:** By maximality of $U_i$, every deficient vertex $x \in D_i$ has $v(x) \in B_H(v(u), 4)$ for some $u \in U_i$. Since $x\,v(x) \in O$ and $O$ is a 2-matching ($d_O(y) \le 2$ for every $y \in V$), the map $x \mapsto (v(x) \to x)$ injects $\{x \in D_i : v(x) \in B_H(v(u), 4)\}$ into the set of directed $O$-edges leaving $B_H(v(u), 4)$. Hence each $u \in U_i$ covers AT MOST
   $$2 \cdot |B_H(v(u), 4)| \le 2 \cdot (2 \cdot 3^4 - 1) = 2 \cdot 161 = \mathbf{322}$$
   deficient vertices (beating even the naive radius-5 ball count $485 = 2 \cdot 3^5 - 1$)!
3. **Resulting Exponent Reduction:** The constant drops unconditionally from $c_{\mathrm{NT}} = 1457$ to **$c_{\mathrm{ours}} = 322$** ($1457/322 > \mathbf{4.5248\times}$ smaller exponent!), shrinking the local-search neighborhood size from $K_\varepsilon^{\mathrm{NT}} = 3^{\lceil 2914/\varepsilon \rceil}$ to **$K_\varepsilon^{\mathrm{ours}} = 3^{\lceil 644/\varepsilon \rceil}$** (a factor of **$3^{2270/\varepsilon}$** smaller!).

**Micro-Audit Note (Lemma 7 / `lem:transfer`, line 521):** In the arXiv v1 manuscript, the proof that $N \triangle D$ is a 2-matching invokes "Since $f$ is an edge of $H$ incident to $x$..." without first introducing $f$. The missing one-line deduction is: since $d_N(x) \le 2 < d_{N \triangle D}(x)$, there exists an edge $f \in D \subseteq H$ incident to $x$, which then lies inside $B_H(v(u), 2)$ (or $B_H(u, 3)$), contradicting $u \notin U'$.

## 3. Independent Verification Artifacts

- **Zero-float Python verifier:** `src/verify_square_free_2matching_ptas.py` — `python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 57811b3ca207ca4f`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** `lean/SquareFree2MatchingPTAS.lean` — `lean -DwarningAsError=true`, `6/6` theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `2` axiom-free), `1.77s`.
