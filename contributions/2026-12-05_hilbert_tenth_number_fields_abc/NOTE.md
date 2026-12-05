# arXiv:2611.24748 — Hilbert's Tenth Problem for Number Fields under $abc$ ($V_K$)

- **Paper**: *On Hilbert's tenth problem for number fields* (Hector Pasten & Xavier Vidaux, 2026).
- **Main Result (`Theorem 1.1`, `Corollary 1.2`)**: For any number field $K$ satisfying Vojta's truncated counting conjecture $V_K$ (equivalently the $abc$ conjecture over $K$ via Belyi maps) and admitting an elliptic curve $E/\mathbb{Q}$ with $0 < \operatorname{rk} E(\mathbb{Q}) = \operatorname{rk} E(K)$ (always satisfied for **every quadratic number field $K$** by Zywina 2025), $\mathbb{Z}$ is Diophantine in $K$ and **Hilbert's tenth problem over $K$ is undecidable**.
  (Uses Burungale's 2026 positive existential Pheidas predicate for $\mathbb{Q}$ inside $K$ to build $\mathbb{Q}$ as Diophantine in $K$ first.)

## 1. Proof Architecture & Core Valuation Chain

1. **Odd-Valuation Lower Bound from $V_K$ (`Lemma 2.2`)**:
   - Fix squarefree $G \in \mathbb{Z}[T]$ of degree $d \ge 7$ and let $\gamma(n) := n \bmod 2 \in \{0,1\}$. For all $n \ge 1$, **$2 \le n + \gamma(n)$**, yielding $2 N^{(1)}(G, x) \le h(G(x)) + N'(G(x)) + O(1) \le d h(x) + N'(G(x)) + O(1)$.
   - Combined with $V_K$: $(d - 2 - \epsilon) h(x) < N^{(1)}(G, x) + O_\epsilon(1)$, multiplying by $2$ gives $(d - 4 - 2\epsilon) h(x) \le N'(G(x)) + O_\epsilon(1)$, so $d \ge 7 \implies (3 - 2\epsilon) h(b) \le N'(G(b)) + O_\epsilon(1)$.

2. **Diophantine Predicate $\Theta(t)$ (`Sec. 3`–`Sec. 6`)**:
   - Let $\Phi \subseteq K$ be a **Pheidas predicate** (`Thm. 3.1`): (Ph1) every $r \in \mathbb{Q}$ with square reduced denominator lies in $\Phi$; (Ph2) outside a finite set $S_\Phi$, no $u \in \Phi$ has a negative odd valuation.
   - Using elliptic local parameter $\xi(U)/\xi(V) \in \mathcal{A} \subseteq \mathbb{Q}^\times$, define:
     $$\Theta(t) \iff G(t) \ne 0 \;\wedge\; \exists \lambda, \beta \in \mathcal{A} \left( \frac{(\lambda - G(t))^2}{G(t)^3} \in \Phi \;\wedge\; \frac{(\beta - t)^2}{\lambda} \in \Phi \right).$$
   - **Z containment (`Lemma 5.1`)**: Elliptic congruences $\lambda \equiv g \pmod{g^2 \mathbb{Z}_p}$ and $\beta \equiv n \pmod{AB \mathbb{Z}_p}$ give even/nonnegative valuations at every prime, putting every $n \in \mathbb{Z}$ ($G(n) \ne 0$) inside $\Theta$.

3. **Odd-Valuation Galois Cancellation & Northcott Finiteness (`Lemma 6.1`, `Lemma 6.2`, `Sec. 7`)**:
   - At any unramified $\mathfrak{p} \notin S$ with odd positive $e = v_{\mathfrak{p}}(G(b))$, $(\lambda/g - 1)^2 / g \in \Phi$ has odd valuation $2 v_{\mathfrak{p}}(\lambda/g - 1) - e$; by (Ph2) it must be $\ge 1$, forcing $v_{\mathfrak{p}}(\lambda) = e$ at all conjugates $\mathfrak{q} \mid p$.
   - The second condition $(\beta - b)^2 / \lambda \in \Phi$ then has odd valuation $2 v_{\mathfrak{q}}(\beta - b) - e \ge 1 \implies v_{\mathfrak{q}}(\beta - b) > 0$.
   - For any $\sigma \in \operatorname{Gal}$ with $\sigma(b) \ne b$, fixing $\beta \in \mathbb{Q}$ forces $v_{\mathfrak{P}}(b - \sigma(b)) = v_{\mathfrak{P}}((\beta - \sigma(b)) - (\beta - b)) > 0$, giving $N'(G(b)) \le h(b - \sigma(b)) + O(1) \le 2 h(b) + O(1)$.
   - Comparing $(3 - 2\epsilon) h(b) \le 2 h(b) + O(1)$ bounds $h(b)$, making $\Theta(K) \setminus \mathbb{Q}$ finite by Northcott's theorem.
