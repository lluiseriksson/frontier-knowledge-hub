# Arborescence Ratio Repairs & Breakthroughs: Refutation of Question 4.4 ($\sqrt{2}^N$ Triangle-Ring), Section 3 $M_0$ Bug Repair & Finite Theorem 1.5 Upgrade, and Infinite Even Sharp Family $H_2 \otimes S_q$ for Remark 2.5 (`arXiv:2612.00800`)

**Target Paper:** Pico Gilman, *"Ratios of Bounds on Arborescences"*, `arXiv:2612.00800` (Nov 2026).

## Main Results, Repairs & Refutations

1. **Critical Bug Repair in Section 3 ($M_0$ vs $B^{\mathsf T} B$ & Line 665 Formula) + Strict Finite-$(n, m)$ Upgrade of Theorem 1.5:**
   - **Bug Identified:** In Section 3, Gilman defines $M_0 = \frac{nm}{4(m-1)} I_m + \frac{n(m-2)}{4(m-1)} J_m$ (trace $\frac{mn}{2}$, eigenvalues $\frac{mn}{4}$ [mult $1$] and $\frac{mn}{4(m-1)}$ [mult $m-1$]) and applies it to the balanced $\pm\frac{1}{2}$ matrix $B$ in Eq. (3.1). However, $M_0 = A^{\mathsf T} A$ belongs to the **$0/1$ adjacency matrix** $A = B + \frac{1}{2} J_{n,m}$, whereas the zero-row/column-sum matrix $B \in \{\pm \frac{1}{2}\}^{n\times m}$ satisfies $B\mathbf{1}_m = 0$, $\operatorname{tr}(B^{\mathsf T} B) = \frac{mn}{4}$, and
     $$B^{\mathsf T} B = M_0 - \frac{n}{4} J_m = \frac{nm}{4(m-1)}\left(I_m - \frac{1}{m} J_m\right)$$
     with eigenvalues **$0$ (mult $1$)** and **$\frac{nm}{4(m-1)}$ (mult $m - 1$)** (`gilman_M0_trace_mismatch`, `balanced_BTB_from_M0_identity`).
   - **Explicit Counterexamples Violating Theorem 1.5:** Because the spurious eigenvalue $\frac{mn}{4}$ is plugged into Eq. (3.1), Gilman's explicit formula for $\maxarb(K_{n,m})$ (line 665) is **false for every even $m \ge 2$** and **strictly exceeds his own Theorem 1.5 upper bound $\frac{e}{2} \approx 1.35914$ for every even $m \ge 2$** (limiting to $e - \frac{1}{2} \approx 2.218 > \frac{e}{2}$):
     - $m = 2$ ($K_{4,2}$): line 665 predicts factor $\frac{3}{2}$ (`3` arborescences), whereas exact Matrix-Tree gives factor $1$ (`2` arborescences).
     - $m = 4$ ($K_{6,4}$ with the $2-(4,2,1)$ design): line 665 predicts factor $\frac{101}{54} \approx 1.870$ (`1616` arborescences), whereas exact Matrix-Tree gives factor $\frac{32}{27} \approx 1.185$ (`1024` arborescences).
     - $m = 6$: line 665 predicts $\frac{12427}{6250} \approx 1.988$ vs true $\frac{3888}{3125} = 1.24416$.
   - **Repaired Exact Formula & Strict Finite-$(n, m)$ Upgrade of Theorem 1.5:** Applying Maclaurin's inequality (`bipartite_maclaurin_upgrade`: $\binom{r}{k} k! \le r^k$ for all $r, k$) to the $r = \min(n, m) - 1$ nonzero eigenvalues of $B^{\mathsf T} B$ strictly sharpens Theorem 1.5 for **all** even $n, m \ge 2$:
     $$\maxarb(K_{n, m}) \;\le\; \frac{1}{2}\left(1 + \frac{1}{r}\right)^r \left(\frac{m}{2}\right)^{n-1}\left(\frac{n}{2}\right)^{m-1} \;<\; \frac{e}{2}\left(\frac{m}{2}\right)^{n-1}\left(\frac{n}{2}\right)^{m-1},$$
     with **exact equality** (for $m \le n$) iff a $2-(m, \frac{m}{2}, \frac{n(m-2)}{4(m-1)})$ design exists.

2. **Complete Refutation of Open Question 4.4 (Planar Simple 2-Connected Triangle-Ring $T_L$ with Exact Base $\sqrt{2} \approx 1.41421 > 3/\mu \approx 1.29048$):**
   - Gilman asks (Question 4.4) whether $\Cay(\mathbb{Z}/N\mathbb{Z}, \{\pm 1, \pm 2, \pm 3\})$ (exponential ratio base $3/\mu \approx 1.2904843$, where $\mu^3 - 3\mu^2 + 2\mu - 1 = 0$) maximizes $\frac{\maxarb(H)}{\minarb(H)}$ on $N$ vertices.
   - **Refutation:** For every $L \ge 3$, let $T_L$ be the planar, simple, 2-connected Eulerian ring of $L$ triangles on $N = 2L$ vertices ($v_0,\dots,v_{L-1}$ of degree $4$, $u_0,\dots,u_{L-1}$ of degree $2$, edges $(v_i,v_{i+1}), (v_i,u_i), (u_i,v_{i+1})$). By degree-2 contraction and Eulerian flux conservation (`triangle_ring_flux_conservation`), every Eulerian orientation of $T_L$ falls into exactly two isomorphism classes (all-forward/backward vs 1-forward/1-backward), giving the **exact** values:
     $$\maxarb(T_L) = 2^{L - 1}, \qquad \minarb(T_L) = L, \qquad \frac{\maxarb(T_L)}{\minarb(T_L)} = \frac{2^{L - 1}}{L} = \frac{1}{N}(\sqrt{2})^N.$$
   - Certified in pure $\mathbb{Z}$: $\frac{23247}{10000} < \mu < \frac{23248}{10000} \implies (3/\mu)^2 < (30000/23247)^2 < 2 = (\sqrt{2})^2$ (`triangle_ring_exact_ratio_beats_gilman_base`), and already at $N = 100$ ($L = 50$), $T_{50}$'s exact ratio beats Gilman's by **$> 8{,}000\times$** (`triangle_ring_beats_gilman_by_8000x_at_N100`).
   - Additionally, the simple **4-regular** blowup $C_L[\overline{K}_2]$ satisfies the exact Pell-Lucas law $\arb(G_{\mathrm{uni}}) = 2^{2L-2}$, $\arb(G_{\mathrm{alt}}) = L \cdot \frac{P_L - 1 - (-1)^L}{2}$ ($P_L = (1+\sqrt{2})^L + (1-\sqrt{2})^L$), achieving exact per-vertex base $2\sqrt{\sqrt{2} - 1} \in (1.287, 1.288)$.

3. **Infinite New Sharp Even Family for Lemma 2.4 (`prop: control det i-x`) Missing from Remark 2.5:**
   - Remark 2.5 recorded sharpness of $\det_{\mathbf{1}^\perp}(I - X) \le (1 + 1/m)^{\lfloor (m-1)/2 \rfloor}$ only for $m \le 3$ and odd $m = 4u - 1$ (skew-Hadamard of order $m + 1$).
   - **New Infinite Even Family ($m = 2q = 8u - 2$):** For **every** skew-Hadamard core $S_q$ of order $q = 4u - 1$ ($S_q^{\mathsf T} = -S_q$, $S_q \mathbf{1}_q = 0$, $S_q^{\mathsf T} S_q = q I_q - J_q$), the Sylvester-doubled matrix $C = H_2 \otimes S_q$ of even order $m = 2q \in \{6, 14, 22, 30, \dots\}$ satisfies $C^{\mathsf T} = -C$, $C\mathbf{1}_m = 0$, $C_{ab} \in \{0, \pm 1\}$ (realized by genuine Eulerian orientations of $K_n \square K_m$ for all even $n \ge 4$), and $C^{\mathsf T} C = m I_m - 2(I_2 \otimes J_q)$ (eigenvalue $m$ with multiplicity $m - 2 = 2r$ and $0$ with multiplicity $2$), attaining $\det_{\mathbf{1}^\perp}(I - C/m) = (1 + 1/m)^{(m-2)/2}$ **with exact equality** (`sylvester_doubled_skew_hadamard_spectrum`, verified explicitly at $m = 6, 14, 22$).
   - Also proved exact sharpness at $m = 4$ via the directed $4$-cycle ($\det(I - C_4/4) = 5/4 = (1 + 1/4)^1$) and certified the unique regular-tournament optimum at $m = 5$ ($m \equiv 1 \pmod 4$): $\det(I - C_5/5) = \frac{176}{125} = 1.408 < \frac{36}{25} = 1.44$.

4. **Exact Cayley Graph Factorizations & Lucas Formula ($k = 2, 3$):**
   - Formalized both $z^3(3 - z - z^2 - z^{-3}) = -(z - 1)^2(z^3 + 3z^2 + 2z + 1)$ and $z^2(2 - z - z^{-2}) = -(z - 1)(z^2 - z - 1)$, verifying the exact closed form $\arb(\Cay(\mathbb{Z}/N\mathbb{Z}, \{1, -2\})) = L_N - 1 - (-1)^N$ vs $\arb(\{1, 2\}) = (2^N - (-1)^N)/3$ via exact Matrix-Tree determinants.

## Verification Artifacts

- **Exact Zero-Float Python Verifier:** [`src/verify_arborescence_ratios_sharp_repairs.py`](src/verify_arborescence_ratios_sharp_repairs.py) — pure stdlib (`int`/`Fraction`), passes `python -W error`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Formalization:** [`lean/ArborescenceRatiosSharpRepairs.lean`](lean/ArborescenceRatiosSharpRepairs.lean) — `20/20` theorems compiled with `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
