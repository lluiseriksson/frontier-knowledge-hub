# arXiv:2611.27008 — Decidability of the Ritt Problem via Differential Valuations

- **Paper**: *The Ritt problem is decidable* (Jason Fang, James Freitag, Matthew Harrison-Trainor, 2026).
- **Problem**: Given characteristic sets $\mathcal{C}, \mathcal{D}$ of prime differential ideals $P, Q \subseteq K\{x_1, \dots, x_n\}$ over a computable ordinary differential field $(K, \delta)$ of characteristic zero with a splitting algorithm, decide whether $P \subseteq Q$. By Golubitsky–Kondratieva–Ovchinnikov (2009), this is computably equivalent to deciding primality of radical differential ideals $\{F\}$, computing non-redundant prime decompositions, and finding finite radical generators from characteristic sets.

## 1. Proof Architecture & Three Core Components

1. **Classical Poisson–Ritt Boundary Witness (Eqs. 1–2)**:
   - For $F_{m,n} = (y')^m y'' - y^n$ over $\mathbb{C}(x)$ (`[F_{m,n}] : (y')^\infty \subseteq [y] \iff m < n`):
     at $m = n = 1$, $(y''' - 1)(3 y''' - 1) - y'' y'''' \in [F_{1,1}] : (y')^\infty$ yet evaluates to $1 \ne 0$ on $y = 0$, witnessing non-containment despite $F_{1,1} \in [y]$.

2. **Two Simultaneous Semi-Algorithms via Valued Arrow `C ~> D` (Sec. 4–5)**:
   - Define theory $T_{K, Q} := T \cup \operatorname{Diag}(K) \cup \Delta_{Q, K}(b)$, where $T$ is Scanlon's (2000) recursively axiomatizable, model-complete theory with quantifier elimination for nontrivially valued existentially closed monotone differential fields of equicharacteristic zero, and $\Delta_{Q, K}(b)$ asserts $b$ is a generic $Q$-point in the residue field $\kappa$.
   - $\mathcal{C} \rightsquigarrow_K \mathcal{D}$ holds iff $T_{K, Q} \models \Phi_{\mathcal{C}, K}(b)$, meaning $b$ pulls back to an $\mathcal{O}$-point where $\mathcal{C}$ vanishes and $H_{\mathcal{C}} \ne 0$.
   - **Three Core Facts**:
     1. *Soundness (`Lem. 5.3`)*: $\mathcal{C} \rightsquigarrow_K \mathcal{D} \implies P \subseteq Q$ (multiplying by $H_{\mathcal{C}}^k$ forces $f(a)=0$ on the lifting, hence $f(b) = \operatorname{res}(f(a)) = 0 \implies f \in Q$).
     2. *Strict Specialization Step (`Lem. 6.1`)*: When $P \subseteq Q$, either $H_{\mathcal{C}} \notin Q$ (trivial lifting $\mathcal{C} \rightsquigarrow_K \mathcal{D}$) or $H_{\mathcal{C}} \in Q$, in which case localizing at $A = (K\{\bar x\}/P)_{Q/P}$ and invoking Lemma 6.2 yields a prime differential ideal $P'$ with $P \subsetneq P' \subseteq Q$ and $\mathcal{C} \rightsquigarrow_K \mathcal{C}'$. By Ritt–Raudenbush ACC, finite chains $\mathcal{C} = \mathcal{C}_0 \rightsquigarrow \cdots \rightsquigarrow \mathcal{C}_n = \mathcal{D}$ exist iff $P \subseteq Q$.
     3. *Arrow Decidability (`Lem. 5.2`)*: Since $T_{K, Q}$ is complete (by Scanlon QE) and uniformly recursively axiomatizable, enumerating consequences decides $\mathcal{C} \rightsquigarrow_K \mathcal{D}$.
   - Parallel search: (i) enumerate certificates $\mathcal{C}_0 \rightsquigarrow \cdots \rightsquigarrow \mathcal{C}_n$ for $P \subseteq Q$; (ii) enumerate $f \in P \setminus Q$ for $P \nsubseteq Q$.

3. **Local Specialization & Cohn Rank-One Monotonicity (`Lem. 6.2–6.3`)**:
   - Extend $A$ to an $L$-maximal differential ring $R \subseteq L = \operatorname{Frac}(A)$ dominating $(A, \mathfrak{m})$, extract next-neighbouring prime differential ideals $\mathfrak{p}_- \subsetneq \mathfrak{p}_+ \subseteq \mathfrak{m}_R$ with $h = H_{\mathcal{C}}(a) \in \mathfrak{p}_+ \setminus \mathfrak{p}_-$ (Morrison Prop. 2.5), form $V = B_+ / \mathfrak{p}_-$ (Morrison Prop. 2.6 rank-1 valuation ring), and apply Cohn's rank-one monotonicity: $\delta \mathfrak{n} \subseteq \mathfrak{n} \implies (r+1)v(\delta a) \ge r v(a)$ for all $r \ge 0$, forcing $v(\delta a) \ge v(a)$ in $\mathbb{R}$.
