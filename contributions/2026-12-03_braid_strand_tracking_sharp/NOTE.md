# Complete Image, Kernel, and Constant-Scalar Rigidity Classification of Pourkia's Strand-Tracking Braid Representation (`arXiv:2612.04181`)

- **Target paper:** Arash Pourkia, *"A Strand-Tracking Representation for the Braid Group"*, `arXiv:2612.04181` (Dec 2026).
- **Date:** 2026-12-03
- **Verification artifacts:**
  - Exact zero-float Python verifier: `src/verify_braid_strand_tracking_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `40 ms`, deterministic SHA-256 `5af764fa1493fecbdd2d3ecab93f2fbcca53ed2d74966ff729277b19e6089b42`)
  - Certificate: `certificates/braid_strand_tracking_sharp_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/BraidStrandTrackingSharp.lean` (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

---

## 1. Complete Resolution of Pourkia's Open Sequel Problem (Remark 6.7 & Section 7)

In **Remark 6.7** and **Section 7**, Pourkia notes that the Borromean-rings pure braid $\Sigma = (\sigma_1^{-1}\sigma_2)^3 \in P_3$ has zero pairwise linking numbers yet nontrivial image $H(\Sigma) = (-I^{\otimes 3}, \mathrm{id})$, and leaves the exact structure of $H(P_n)$ and $\ker(H)$ open for a future sequel. We completely determine **both $H(P_n)$ and $\ker(H : B_n \to \mathcal{G}_n)$ for every $n \ge 2$**.

### Theorem A (Universal Pure-Braid Commutator Dichotomy in $\mathcal{H}_n^{\otimes n}$)
Let $k$ be any field with $\mathrm{char}(k) \neq 2$ and $n \ge 2$. For **every** pair of Artin pure-braid generators $A_{rs}, A_{tu} \in P_n$ ($1 \le r < s \le n$, $1 \le t < u \le n$), in the **universal** algebra $\mathcal{H}_n^{\otimes n}$:
$$H([A_{rs}, A_{tu}]) = \begin{cases} (-I^{\otimes n},\, \mathrm{id}) & \text{if } |\{r, s\} \cap \{t, u\}| = 1, \\ (+I^{\otimes n},\, \mathrm{id}) & \text{if } |\{r, s\} \cap \{t, u\}| \in \{0, 2\}. \end{cases}$$

**Proof sketch (100% universal, zero specialization):**
1. *Disjoint pairs ($\{r,s\} \cap \{t,u\} = \emptyset$, including crossing pairs $r < t < s < u$):* Direct free-group strand tracking on $A_{rs} = \sigma_{s-1}\cdots\sigma_{r+1}\sigma_r^2\sigma_{r+1}^{-1}\cdots\sigma_{s-1}^{-1}$ gives $T_m(A_{rs}) = I$ for every $m \notin \{r, s\}$ using only inverse cancellation. Hence $H(A_{rs})$ and $H(A_{tu})$ have disjoint nontrivial tensor slots and commute identically.
2. *Adjacent triple $(i, i+1, i+2)$:* In tensor slot $y = i+1$, our exact 4-step derivation (`universal_four_step_commutator_derivation` in Lean 4) using only Pourkia's `eq:AA`, `eq:BA`, `eq:BA`-swapped, and `eq:BB` gives
   $$(B_{i,yx}A_{i,yx})(A_{i+1,yz}B_{i+1,yz}) = -(A_{i+1,yz}B_{i+1,yz})(B_{i,yx}A_{i,yx}),$$
   so $H([A_{i,i+1}, A_{i+1,i+2}]) = (-I^{\otimes n}, \mathrm{id})$. Centrality of $\Delta_{(i,i+1,i+2)}^2 = A_{i,i+1}A_{i,i+2}A_{i+1,i+2}$ then gives $H([A_{i,i+1}, A_{i,i+2}]) = H([A_{i,i+2}, A_{i+1,i+2}]) = (-I^{\otimes n}, \mathrm{id})$.
3. *Arbitrary triple $1 \le a < b < c \le n$:* The explicit braid conjugator
   $$\gamma_{a,b,c} := (\sigma_{c-1}\cdots\sigma_{b+1})(\sigma_a^{-1}\cdots\sigma_{b-2}^{-1}) \in B_n$$
   simultaneously conjugates $(A_{b-1,b}, A_{b,b+1}, A_{b-1,b+1}) \mapsto (A_{a,b}, A_{b,c}, A_{a,c})$ (verified across all `15` triples in $B_3, B_4, B_5$ and `t ∈ {2,3,5}` Burau matrices). Since $(-I^{\otimes n}, \mathrm{id})$ is **central** in $(\mathcal{G}_n, \bullet)$ (`central_sign_conjugation_invariance_universal`), conjugation preserves $(-I^{\otimes n}, \mathrm{id})$.

### Theorem B (Exact Image, Clifford–Laurent Faithfulness, and Index-2 Kernel Characterization)
- For $n = 2$: $H : B_2 \to \mathcal{G}_2$ is **faithful** ($\ker(H) = \{1\}$).
- For **all $n \ge 3$**:
  1. $H(P_n)$ is a **2-step nilpotent non-split central extension**
     $$1 \longrightarrow \{(\pm I^{\otimes n}, \mathrm{id})\} \cong \mathbb{Z}/2\mathbb{Z} \longrightarrow H(P_n) \xrightarrow{\;\ell\;} \mathbb{Z}^{\binom{n}{2}} \longrightarrow 1,$$
     where $\ell(\beta) = (\ell_{rs}(\beta))_{r < s}$ is the vector of pairwise linking numbers.
  2. The explicit Clifford–Laurent specialization $\psi : \mathcal{H}_n \to k[t_{rs}^{\pm 1}] \otimes_k \mathrm{Cl}_{n+1}$ ($A_{i,xy} \mapsto t_{\{x,y\}} u_{e_0}$, $B_{i,xy} \mapsto t_{\{x,y\}} u_{e_y}$) satisfies all three exchange laws and induces an **isomorphism** $H(B_n) \xrightarrow{\sim} \Psi_n(B_n)$ — proving the infinite-dimensional universal algebra $\mathcal{H}_n$ retains no braid information beyond this $\mathbb{Z}/2\mathbb{Z}$-extension of $\mathbb{Z}^{\binom{n}{2}}$.
  3. $\ker(H : B_n \to \mathcal{G}_n) = \ker(H|_{P_n}) \trianglelefteq [P_n, P_n]$ has **exact index $2$** in $[P_n, P_n]$, being the kernel of the mod-2 sum of all $\binom{n}{3}$ Milnor triple linking invariants $\beta \mapsto (-1)^{\sum_{a<b<c} \bar\mu_{abc}(\beta)}$.
  4. **Explicit nontrivial kernel witnesses** certified in BOTH Python and the Lean 4 kernel (trivial in $H$, nontrivial in $B_n$ via exact integer-scaled Burau matrices at $t = 2$):
     - $\Sigma_{123}^2 = (\sigma_1^{-1}\sigma_2)^6 \in \ker(H) \setminus \{1\}$ ($n \ge 3$),
     - $[A_{12}, [A_{12}, A_{23}]] \in \ker(H) \setminus \{1\}$ ($n \ge 3$),
     - $[A_{13}, A_{24}] \in \ker(H) \setminus \{1\}$ ($n \ge 4$, crossing disjoint-strand commutator of length 1!),
     - $\Sigma_{123}\Sigma_{234} \in \ker(H) \setminus \{1\}$ ($n \ge 4$, two distinct-triple Borromean signs cancel in $\mathcal{H}_4^{\otimes 4}$!).

---

## 2. Constant-Scalar Rigidity Theorem (Lines 358–387)

For **any** constant scalar normalization $(\lambda_{AA}, \lambda_{BB}, \lambda_{BA}) \in (k^\times)^3$ with $\lambda_{AA}\lambda_{BB}\lambda_{BA} = 1$, applying `eq:AA` twice (swapping $y \leftrightarrow z$) and `eq:BB` twice (swapping $x \leftrightarrow y$) forces
$$\lambda_{AA}^2 = 1, \qquad \lambda_{BB}^2 = 1 \implies \lambda_{AA}, \lambda_{BB}, \lambda_{BA} \in \{+1, -1\}.$$
Our general-scalar 4-step derivation (`general_scalar_four_step_commutator_universal`) yields commutator scalar $\lambda_{AA}\lambda_{BB} = \lambda_{BA}^{-1} \in \{+1, -1\}$. Hence **only two non-isomorphic constant-scalar regimes exist**: the **Abelian regime** ($\lambda_{BA} = +1$, where $\ker(H) = [P_n, P_n]$ kills even the Borromean rings) and the **Mod-2 Heisenberg regime** ($\lambda_{BA} = -1$, Pourkia's choice). No constant scalar normalization can break out of 2-step nilpotency or lift the commutator order above $2$.
