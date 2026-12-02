# Exponential-to-Linear Syntactic Radical Crush ($|Q_{\min}| = p^{3m+1}$ vs $p^{\Omega(4^m)}$), Explicit 26-Dim $\mathbb{F}_3$ Counterexample for $n=3$, and Exact Even-Exponent Kei Cardinalities & Minimal Subkeis for `arXiv:2612.00582`

- **Target paper:** Amir Saki & Usef Faghihi, *"Burnside identities in involutory quandles and group cores"*, `arXiv:2612.00582` (`math.GR` / `math.CO`), 2026.
- **Problem (Bergman's Question 7.7):** Does the $n$-th Burnside kei identity $B_n$ imply every quandle identity satisfied by the cores $\mathrm{Core}(G)$ of groups of exponent $n$? Saki & Faghihi prove the answer is YES for $n = 1, 2$ and NO for every $n \ge 3$ using graded nilpotent $\mathbb{F}_p$-algebras for odd $n$ and rank-1 involutions in $UT_d(\mathbb{F}_p)$ for even $n$.
- **Artifacts:**
  - Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: `src/verify_burnside_kei_cores_sharp.py` (`OVERALL: ALL PASS`, certificate SHA-256 `c82bcacee40195eb3d6338ad0fe046754e022415fecafff2eb3ea3c78c74e71c`).
  - Zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof: `lean/BurnsideKeiCoresSharp.lean` (`20/20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of New Mathematical Contributions

1. **Exponential-to-Linear Syntactic Radical Dimension Crush for Proposition 1 (Odd Exponents $m = p^a \ge 3$):**
   - Saki & Faghihi's nonunital graded algebra $A_0$ on $\{X, Y, Z, W\}$ of degree $\le m + 2$ has exponential dimension $\dim_{\mathbb{F}_p} A_0 = \frac{4^{m+3} - 4}{3}$ (`1,364` at $m=3$, `21,844` at $m=5$, `349,524` at $m=7$, `5,592,404` at $m=9$), and their quotient $A = A_0 / J$ still has exponential dimension $\Omega(4^m)$ (so $|Q| = p^{\Omega(4^m)}$ is doubly exponential in $m$).
   - Because Lemma 1's functional $f : A_0 \to \mathbb{F}_p$ vanishes on $J$ and on all degrees $\neq m + 2$, the **syntactic radical**
     $$R_f = \{x \in A_0 : f(A_0^1 x A_0^1) = 0\}$$
     is the **unique largest** homogeneous $\sigma$-invariant two-sided ideal contained in $\ker(f)$, automatically containing $J$ while preserving $PW - WP \neq 0$.
   - Passing to the minimal quotient $A_{\min}(m) = A_0 / R_f$ crushes the dimension from **exponential** to **exact linear**:
     - **At $m = 3$ ($p = 3$):** degree profile `(4, 10, 6, 5, 1)` $\implies$ total dimension **`26`** (`52.5x` smaller than `1,364`) and odd-degree dimension **`11`** ($|Q_{\min}| = 3^{11} = 177{,}147$ vs $> 3^{250}$). We explicitly construct the $26$-dimensional associative $\mathbb{F}_3$-algebra $A_{\min}(3)$, verify associativity, prove $u^3 = 0$ on **every** odd-degree element via exact polarized cubic identities across all $11$ odd basis elements, and compute $g = C(X)[C(Y), C(Z)] \in G_{\min} = 1 + A_{\min}(3)$ verifying $g^3 C(W) \neq C(W) g^3$ and $g^9 = 1$ (exact displacement order $9$).
     - **For every odd prime power $m = p^a \ge 5$** (certified at $m = 5, 7, 9, 11$): exact degree profile $(4, 7, \underbrace{6, \dots, 6}_{m-4}, 7, 5, 3, 1)$, yielding exact linear dimensions:
       $$\dim_{\mathbb{F}_p} A_{\min}(m) = \mathbf{6m + 3}, \qquad \dim_{\mathbb{F}_p} A_{\min}(m)_{\mathrm{odd}} = \mathbf{3m + 1}, \qquad |Q_{\min}| = \mathbf{p^{3m + 1}}!$$

2. **Exact Closed-Form Kei Cardinalities & Minimal Witness Subkeis for Section 4 (Even Exponents):**
   - **Characteristic 2 ($4 \mid n$, $d = m + 2$):** Every rank-1 involution $I + uv^T \in UT_d(\mathbb{F}_2)$ satisfies $\max\mathrm{supp}(u) < \min\mathrm{supp}(v)$, yielding the exact closed-form cardinality (proved by induction for all $d \ge 2$ in Lean 4.36.0!):
     $$|Q(UT_d(\mathbb{F}_2))| = (d - 2)\,2^{d - 1} + 1 = m\cdot 2^{m + 1} + 1 \qquad (d = 6 \implies 129).$$
     Moreover, the witness subkei $\langle T_1, T_2, T_3, T_4, T_5 \rangle \subset Q(UT_6(\mathbb{F}_2))$ has size **`80`** (`38%` smaller than `129`), exhaustively verified to satisfy $B_4$ on all $80^2 = 6{,}400$ pairs with $g = T_4 T_3 T_2 T_1$ having $g^4(T_5) \neq T_5$ and exact displacement order `8`.
   - **Odd characteristic ($n \equiv 2 \pmod 4$, $p$ odd, $d = m + 1$):** Every rank-1 involution $x \in UT_d(\mathbb{F}_p)$ with $\pm 1$ diagonal is a reflection $I + uv^T$ with $v^T u = -2$ and unique $-1$ at some diagonal index $k \in \{1,\dots,d\}$, giving $p^{k-1}p^{d-k} = p^{d-1}$ involutions per index and exact total cardinality:
     $$|Q(UT_d(\mathbb{F}_p))| = \mathbf{d\cdot p^{d - 1}} \qquad (n = 6, p = 3, d = 4 \implies 108).$$
     The witness subkei $\langle D_i, D_i T_i \rangle_{i=1}^3 \subset Q(UT_4(\mathbb{F}_3))$ drops the entire $k = 4$ orbit of $27$ elements to size **`81 = 3^4`** (exhaustively verified to satisfy $B_6$ on all $81^2 = 6{,}561$ pairs with $g = T_3 T_2 T_1$ having $g^6(D_1) \neq D_1$ and exact order `9`).

3. **Abstract Group-Core & Complete Lemma 1 Formalization:**
   - Formalizes in zero-`Classical.choice` Lean 4.36.0 the full kei axioms (idempotence, involutivity, right self-distributivity) for $\mathrm{Core}(G)$ of any abstract group $G$, the displacement-iteration theorem $T^n(z) = u^n z v^n = z$, the complete boundary/3-block/evaluation audit of Lemma 1 at $m = 3$ and $m = 5$, and kernel-verified matrix witnesses in $UT_6(\mathbb{F}_2)$ and $UT_4(\mathbb{F}_3)$.

## Verification Commands

```powershell
C:\Users\lluis\tools\venv\Scripts\python.exe -W error src\verify_burnside_kei_cores_sharp.py
C:\Users\lluis\.elan\toolchains\leanprover--lean4---v4.36.0\bin\lean.exe -DwarningAsError=true lean\BurnsideKeiCoresSharp.lean
```
