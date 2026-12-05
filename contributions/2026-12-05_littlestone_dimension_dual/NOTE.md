# arXiv:2611.26721 — Singly Exponential Bound for Littlestone Dimension vs. Dual Littlestone Dimension

- **Paper**: *Littlestone Dimension and Its Dual* (Pooya Hatami, Chavdar Lalov, Ohio State University, 2026).
- **Main Result (Theorem 1)**: Settles the Malliaris–Moran (2024) open problem by sharpening Hodges' (1981) doubly exponential bound $\operatorname{Ldim}(\mathcal{H}) \le 2^{2^{O(\operatorname{Ldim}^*(\mathcal{H}))}}$ down to the optimal singly exponential bound:
  $$\operatorname{Ldim}(\mathcal{H}) \le \frac{3^{2d+1} - 1}{2} < \frac{3}{2} \cdot 9^{\operatorname{Ldim}^*(\mathcal{H})}, \qquad d := \operatorname{Ldim}^*(\mathcal{H}).$$
- **Tightness witness**: The full concept class $\{0,1\}^{2^d}$ on $2^d$ points achieves $\operatorname{Ldim} = 2^d$ and $\operatorname{Ldim}^* = d$, proving exponential scaling in $d$ is tight up to the base ($2$ vs. $9$).

## 1. Proof Architecture & Core Combinatorial Identities

1. **Dual Littlestone Recursion (Fact 1, Eq. 2)**:
   - For any hypothesis $h \in \mathcal{H}$, $(\mathcal{H}^*)^{h,b}$ coincides with $(\mathcal{H}|_{h^{-1}(b)})^*$ up to duplicate points:
     $$\operatorname{Ldim}^*(\mathcal{H}) \ge 1 + \min_{b \in \{0,1\}} \operatorname{Ldim}^*\bigl(\mathcal{H}|_{h^{-1}(b)}\bigr).$$

2. **Tree Ramsey Splitting & Path Lemma (Fact 2, Lemma 1)**:
   - Define the depth sequence $N_0 = 2$ and $N_{j+1} = 3 N_j - 1$, giving exact closed form $N_j = \frac{3^{j+1} + 1}{2}$.
   - **Combinatorial Decomposition (`N_{j+1} = N_j + (2N_j - 1)`)**: Given a shattered binary tree of depth $N_{j+1}$:
     - Top $N_j$ levels yield a path $R$ with nonempty fibers $R_0, R_1$ satisfying $\operatorname{Ldim}^*(\mathcal{H}|_{R_0}) + \operatorname{Ldim}^*(\mathcal{H}|_{R_1}) \ge j$.
     - Subtree $T_1$ below $R$ has depth $2N_j - 1 = N_j + N_j - 1$. Coloring internal nodes by $h(x) \in \{0,1\}$ guarantees by the Tree Ramsey Lemma an embedded monochrome shattered tree $T_2$ of depth $N_j$ inside $h^{-1}(c)$.
     - Induction on $T_2$ yields path $Q \subseteq h^{-1}(c)$ with $\operatorname{Ldim}^*(\mathcal{H}|_{Q_0}) + \operatorname{Ldim}^*(\mathcal{H}|_{Q_1}) \ge j$.
     - If $m_0 + m_1 = j$ (where $m_b = \max(\operatorname{Ldim}^*(\mathcal{H}|_{R_b}), \operatorname{Ldim}^*(\mathcal{H}|_{Q_b}))$), applying Dual Littlestone Recursion on $h|_{R_{1-c} \cup Q_{1-c}}$ lifts $\operatorname{Ldim}^*(\mathcal{H}|_{X_{1-c}(P)}) \ge m_{1-c} + 1$, giving total $\ge j + 1$.

3. **Contradiction at $j = 2d$**:
   - A shattered tree of depth $N_{2d}$ forces $\operatorname{Ldim}^*(\mathcal{H}|_{X_0}) + \operatorname{Ldim}^*(\mathcal{H}|_{X_1}) \ge 2d$, hence both equal $d$ by monotonicity. Dual recursion on $X_0 \cup X_1$ gives $\operatorname{Ldim}^*(\mathcal{H}) \ge d + 1$, contradiction. Thus $\operatorname{Ldim}(\mathcal{H}) \le N_{2d} - 1 = \frac{3^{2d+1} - 1}{2} < \frac{3}{2} \cdot 9^d$.

4. **Dichotomy Lemma & Quadratic-Exponent Proof (Section 4, Lemma 2)**:
   - When $\operatorname{Ldim}(\mathcal{H}) \ge k \ell$ ($k \ge 0, \ell \ge 1$), subadditivity ($\operatorname{Ldim}(\mathcal{H}) \le \operatorname{Ldim}(\mathcal{H}|_{\mathcal{X}'}) + \operatorname{Ldim}(\mathcal{H}|_{\mathcal{X} \setminus \mathcal{X}'})$) gives either a balanced splitter with $\operatorname{Ldim} \ge \ell$ on both fibers, or an extended threshold of size $k$, yielding the weaker quadratic bound $2^{\binom{t+1}{2}}$ via $k = 2^t, \ell = 2^{\binom{t}{2}}$.
