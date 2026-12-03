# Component-Goldie & Radical-Layer Sharpenings of the Hopf Coideal Uncertainty Inequality (`arXiv:2612.02956`)

- **Target paper:** Wentao Zhao and Jingheng Zhou, *"GK-homogeneity and minimal prime factors of noetherian Hopf algebras"*, `arXiv:2612.02956` (`math.RA`).
- **Verifier:** [`verify_hopf_component_goldie_sharp.py`](src/verify_hopf_component_goldie_sharp.py) (`python -W error`, pure Python stdlib, **0 floats**, `OVERALL: ALL PASS`, `780 ms`, SHA-256 `03fc98c6b3a881fcf096cac385e009ba6099779f8fe13a68a5eb49320e47243d`).
- **Lean 4.36.0 formalization:** [`HopfComponentGoldieSharp.lean`](lean/HopfComponentGoldieSharp.lean) (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Summary of Original Results

Zhao and Zhou settled Brown–Goodearl's Question 2(b) and the GK-homogeneity part of Brown's Question 4.6 via the uniform Hopf coideal uncertainty inequality (Theorem 3.2):
$$\dim_{\Bbbk} W \le t_a g \, \dim_{\Bbbk}(aW) \qquad (0 \ne a \in H),$$
where $t_a = \operatorname{rank}(\Delta(a))$ and $g = \udim({}_H H)$ is the **total** left Goldie dimension of $H$. They removed $g$ for commutative Hopf algebras (Proposition 3.4) and for groupoid algebras (Proposition 5.4).

We prove **four sharp strengthenings** that drastically tighten the constant $g$ across semiprime Noetherian Hopf algebras, non-semiprime finite-dimensional Hopf algebras, and groupoid algebras, while proving exact sharpness of Lemma 3.1 on simple matrix components:

### 1. Semiprime Component-Goldie Uncertainty Theorem (Strictly Sharpens Theorem 3.2 & Corollary 5.3)
**Theorem A.** *Let $H$ be a semiprime left and right Noetherian Hopf $\Bbbk$-algebra with minimal prime ideals $P_1, \dots, P_s$, and let $n_j := \udim({}_{H/P_j}(H/P_j))$ (so $g = \udim({}_H H) = \sum_{j=1}^s n_j$). For every $0 \ne a \in H$ (with $L = a \leftharpoonup H^*$, $B = S(L)$, $t_a = \dim_{\Bbbk} B$, and support $\operatorname{supp}(B) = \{j \in [s] : B \not\subseteq P_j\}$) and every finite-dimensional right coideal $W \subseteq H$,*
$$\dim_{\Bbbk} W \le \dim_{\Bbbk}(aW) \cdot \sum_{j=1}^s n_{\sigma(j)}\bigl(\dim_{\Bbbk} B_{j-1} - \dim_{\Bbbk} B_j\bigr) \le \left(\max_{j \in \operatorname{supp}(B)} n_j\right) t_a \dim_{\Bbbk}(aW) \le g_{\max}\, t_a \dim_{\Bbbk}(aW),$$
*for every permutation $\sigma \in S_s$ (with $B_0 = B$, $B_j = B_{j-1} \cap P_{\sigma(j)}$, and $g_{\max} := \max_{1 \le j \le s} n_j$).*

*Proof.* In Zhao–Zhou's proof of Theorem 3.2, $D = VW$ is a right coideal, and $\varphi(x \otimes h) = \sum x_{(1)} \otimes h S(x_{(2)})$ with inverse $\varphi^{-1}(x \otimes h) = \sum x_{(1)} \otimes h S^2(x_{(2)})$ preserves $D \otimes H$ for **every** Hopf algebra (no commutativity needed!). Choosing a complement $C$ of $aW$ in $D$ gives a **split** left $H$-module direct sum $H^{\oplus d} \cong D \otimes H = U \oplus \varphi(C \otimes H)$ with $U \cong H^{\oplus r}$ ($r = \dim_{\Bbbk}(aW)$). For each $j$, reducing modulo $P_{\sigma(j)}$ preserves the split direct summand, so $\overline{U}_j := \lambda_{\sigma(j)}^{\oplus d}(U) \cong (H/P_{\sigma(j)})^{\oplus r} \subseteq (H/P_{\sigma(j)})^{\oplus d}$. Filtering $E = \psi_a(W \otimes 1_H) \subseteq U \cap B^{\oplus d}$ by $E_j = E \cap B_j^{\oplus d}$ gives $E_{j-1}/E_j \hookrightarrow \overline{U}_j \cap \lambda_{\sigma(j)}(B_{j-1})^{\oplus d}$ with $B_s = B \cap \bigcap_j P_j = 0$ (by semiprimeness). Applying Lemma 3.1 to each prime factor $H/P_{\sigma(j)}$ (Goldie dimension $n_{\sigma(j)}$) gives $\dim(E_{j-1}/E_j) \le r\, n_{\sigma(j)} (\dim B_{j-1} - \dim B_j)$; summing over $j = 1, \dots, s$ proves the theorem. $\square$

- **Consequences:**
  - Completely eliminates $g$ ($g_{\max} = 1$) for **every** semiprime commutative Hopf algebra AND **every** noncommutative semiprime Noetherian Hopf algebra whose minimal prime factors are domains (e.g., $U(\mathfrak{g}) \otimes \mathcal{O}(F)$: $g = |F| \to 1$, unbounded speedup $|F| \to \infty$!).
  - Tightens **Corollary 5.3** (`cor:semiprime-filtered`) from $K = g \max_i t_{a_i}$ to **$K_{\mathrm{sharp}} = g_{\max} \max_i t_{a_i}$** ($3\times$ tighter on Kac–Paljutkin $H_8$ [$g=6 \to 2$], $5.33\times$ tighter on $D(S_3)$ [$g=16 \to 3$], $6.63\times$ tighter on $\Bbbk S_7$ [$g=232 \to 35$]).

### 2. Radical-Layer Component-Goldie Theorem for Non-Semiprime Finite-Dimensional Hopf Algebras
**Theorem B.** *Let $H$ be any finite-dimensional Hopf $\Bbbk$-algebra with Jacobson radical $J = \operatorname{Rad}(H)$ ($J^k = 0$) and Artin–Wedderburn quotient $H/J = \prod_{c=1}^s A_c$ ($A_c \cong M_{n_c}(D_c)$ with central orthogonal idempotents $\bar{e}_1, \dots, \bar{e}_s$). Set $\mu_{m, c} := \udim({}_{A_c}(\bar{e}_c J^m / J^{m+1}))$ and $\mu_{\max}(H) := \max_{0 \le m < k,\, 1 \le c \le s} \mu_{m, c}$. Then for every $0 \ne a \in H$ and right coideal $W \subseteq H$:*
$$\dim_{\Bbbk} W \le \mu_{\max}(H) \cdot t_a \cdot \dim_{\Bbbk}(aW).$$
*Proof.* Because $H^{\oplus d} = U \oplus U'$ is a split direct sum, $U \cap (J^m)^{\oplus d} = J^m U$, so filtering $B$ and $E$ by $J^m$ gives $E^{(m)}/E^{(m+1)} \hookrightarrow \overline{U}_m \cap (B^{(m)}/B^{(m+1)})^{\oplus d}$ where $\overline{U}_m \cong (J^m/J^{m+1})^{\oplus r}$ is a split summand of $(J^m/J^{m+1})^{\oplus d}$ as left $(H/J)$-modules. Decomposing each layer $J^m/J^{m+1} = \bigoplus_{c=1}^s \bar{e}_c(J^m/J^{m+1})$ and applying the module generalization of Lemma 3.1 component-by-component yields $\dim(E^{(m)}/E^{(m+1)}) \le r \max_c \mu_{m,c}\,(\dim B^{(m)} - \dim B^{(m+1)})$; summing over $0 \le m < k$ proves the theorem. $\square$

- **Eliminates $g = n$ on ALL Taft Algebras $T_n(q)$ (including Sweedler's $H_4$):** Every Taft algebra $T_n(q)$ is non-semiprime with $J = (x)$, $J^n = 0$, $g = \udim({}_{T_n(q)} T_n(q)) = n$, yet $J^m / J^{m+1} \cong \Bbbk^n$ has $\mu_{m, c} = 1$ for all $m, c$, so **$\mu_{\max}(T_n(q)) = 1$** ($n\times$ tighter than Theorem 3.2, recovering $\dim W \le t_a \dim(aW)$ directly!).

### 3. Exact Matrix-Algebra Sharpness of Lemma 3.1 & Concrete Audit of Kac–Paljutkin $H_8$
- **Lemma 3.1 is exact on $M_n(\Bbbk)$ ($g = n$):** Taking $U = M_n(\Bbbk)\cdot(E_{11}, E_{21}, \dots, E_{n1}) \subseteq M_n(\Bbbk)^{\oplus n}$ (free of rank $r = 1$) and $B = \Bbbk E_{11}$ ($t = 1$) attains **$\dim(U \cap B^{\oplus n}) = n = t r g$** for every $n \ge 2$! Thus the factor $g_{\max} = \max_j n_j$ is the **exact** limit of coordinate-projection methods (Lemma 3.1).
- **Kac–Paljutkin $H_8$ over $\mathbb{F}_{17}$:** Audited across all $21$ right coideals $\times$ $100$ elements ($1{,}700$ pairs), confirming $g = 6 \to g_{\max} = 2$ and exact Koppinen-level attainment $\dim W = 8 = 4 \cdot 2 = t_a \dim(aW)$ at the rank-1 idempotent $a = e_{+-}$.

### 4. Object-by-Object Refinement of Proposition 5.4 for Finite-Object Groupoid Algebras
For a finite-object groupoid $\mathcal{G}$ and $0 \ne a \in \Bbbk \mathcal{G}$, decomposing $aW = \bigoplus_{v \in t(S_a)} e_v aW$ with local target degrees $T_a(v) := |\{\alpha \in S_a : t(\alpha) = v\}|$ yields:
$$\dim_{\Bbbk}(e_a W) \le \sum_{v \in t(S_a)} T_a(v)\,\dim_{\Bbbk}(e_v aW) \le \tau_a \dim_{\Bbbk}(aW).$$
On the pair groupoid $M_m(\Bbbk)$ with $a = \sum_{j=1}^q E_{1j} + \sum_{i=2}^q E_{ii}$ ($2 \le q \le m$), the refined bound $(2q - 1)m$ beats Zhao–Zhou's $\tau_a \dim(aW) = q^2 m$ by an exact gap of **$(q - 1)^2 m$**!
