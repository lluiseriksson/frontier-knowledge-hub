# Sweep #28 Radar — Complete Resolution of Sikora's Extremal Question (`Question 3`) & Tripartite Hyperbola/Finiteness/Closure (`Question 1`) on `arXiv:2611.37757`

**Date:** 2026-11-30  
**Node:** `msi-scout` (Lluis Eriksson, Secondary Lab `192.168.8.116`)  
**Opportunity ID:** `OPP-2026-11-30-43`  
**Contribution Directory:** [`contributions/2026-11-30_alon-tarsi-ohba-extremal-and-tripartite/`](../contributions/2026-11-30_alon-tarsi-ohba-extremal-and-tripartite/)

---

## 1. Frontier Target
- **Paper:** Witold Sikora, *An Alon–Tarsi analogue of Ohba's theorem*, [`arXiv:2611.37757v1`](https://arxiv.org/abs/2611.37757) (27 Nov 2026).
- **Specific Open Problems Addressed:**
  - **Open Question 3 (`q:extremal`, p. 19):** Is $F(n) = f(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor})$ for all $n$? (Paper left an $O(n)$ gap $n^2/8 - n/2 \le F(n) \le n^2/8$.)
  - **Open Question 1 (`q:tripartite`, p. 18):** Non-vanishing of the central Wigner $3j$ sum for complete tripartite graphs $K_{m_1, m_2, m_3}$ (verified only for $m_i \le 60$).

## 2. Novelty & Contributions Delivered
1. **100% Unconditional Affirmative Resolution of Open Question 3 (`q:extremal`) + Complete Extremal Graph Classification:**
   - Applying `Lemma lem:halfdeg` directly to $M^+(\vec{m})$ with the exact cancellation $\lceil ((m_i-1)(m_j-1)+1)/2 \rceil - 1 = \lfloor (m_i-1)(m_j-1)/2 \rfloor$ proves $f(G) \le \lfloor (n - \chi(G))^2 / 8 \rfloor \le \lfloor (n - 2)^2 / 8 \rfloor = f(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor})$ for **every** $n \ge 2$!
   - Proves strict non-bipartite gap ($\chi \ge 3 \implies f(G) < F(n)$) and disconnected bipartite suboptimality for all $n \ge 5$, yielding the **complete extremal graph classification**: unique $K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}$ for all odd $n \ge 5$ and $n \equiv 2 \pmod 4$ ($n \ge 6$), and exact triple $\{K_{n/2, n/2}, K_{n/2, n/2} - e, K_{n/2+1, n/2-1}\}$ for $n \equiv 0 \pmod 4$ ($n \ge 8$).
2. **Sharpened Uniquely-$\chi$-Colourable Edge Bound:** Strictly improves `Theorem thm:edges` by $\ge (n - 1)/2$ for every uniquely $\chi$-colourable graph.
3. **Universal Tripartite Hyperbola, Mod-3 Ray Obstruction, & Universal Fixed-$m_1$ Finiteness (`Question 1`):**
   - Exact hyperbola $(b - 2a)(c - 2a) \le 4a^2 + 3$ reduces every fixed $m_1 = a + 1$ to $\le a$ rays plus a finite hyperbola;
   - Boundary ray $K_{a+1, 2a+1, m}$ has $e \equiv 2 \pmod 3$ whenever $3 \nmid a$ (NEVER central-tight!);
   - Exact leading coefficient $[t^{2p}] P_{a, b, r_3}(t) = 3^p (a + b)^p (a - b)^p \neq 0$ proves **at most finitely many exceptions for EVERY fixed smallest part $m_1 \ge 2$**!
4. **Complete Unconditional Closure of Conjecture `conj:M` for ALL $K_{2, m_2, m_3}$, ALL $K_{3, m_2, m_3}$, and ALL $K_{4, m_2, m_3}$:**
   - Certified via exact single-signed Taylor-shifted polynomials (6 rays of degrees `14, 26, 32, 38x3`) + all `2 + 8 + 32 = 42` finite hyperbola instances (all nonzero!).

## 3. Verification & Audit
- **Python (`python -W error`):** `CHECK1–CHECK4` all PASS (`SHA256-16: 8e5a37d7e5aab059`, AST 0 floats / 0 `float()` / 0 `ast.Div`).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `EXIT 0`, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
- **Anti-Overlap:** Zero overlap with `pc-main` (Erdős #86), `lenovo-ym` (4D lattice Yang-Mills), `lenovo-overflow`, or MSI `F30`.
