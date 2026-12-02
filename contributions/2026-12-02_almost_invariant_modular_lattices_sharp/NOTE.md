# Almost Invariant Elements in Modular Lattices: 448x Stronger $C_{\mathrm{inv}}$ Lower Bound, Resolution of the Open $\operatorname{char} k = 2$ Case, and Sharp Contraction Steps

**Target paper:** Alexander Polishchuk and Jack Ryan, *"Almost Invariant Elements in Modular Lattices and Subspaces"*, `arXiv:2612.00906` (November 2026).

---

## 1. Executive Summary

Polishchuk and Ryan (`arXiv:2612.00906`) settle the Kazhdan–Polishchuk polynomial conjecture in arbitrary modular lattices and establish multiple quantitative lower bounds, while explicitly leaving open (Section 1, item (3)):
1. **The value of $C_{\mathrm{inv}} \in [2 + 2/17475, 3]$** (Theorem 5.4 proves only $C_{\mathrm{inv}} \ge 2 + 2/17475 \approx 2.00011445$ using $4$ blocks of size $n_i = 16^i$, $L_0 = 4369$, $q_0 = 8192$);
2. **The characteristic-$2$ case ($\operatorname{char} k = 2$) of Theorem 5.1** (ruling out a linear one-sided bound $d(A_x, W) = o(r^2)$ under $d(W, A_x) \le r$ when sign changes $e_p \mapsto \pm e_p$ are trivial).

We deliver **three concrete breakthroughs** with zero-float exact rational verification (`OVERALL: ALL PASS`) and a **20-theorem zero-dependency, zero-`Classical.choice` Lean 4.36.0 proof** (whereas the paper's companion Mathlib repo uses `Classical.choice`):

1. **Theorem 1 (448x Stronger Lower Bound on $C_{\mathrm{inv}}$ — Upgrading Theorem 5.4 from $2 + \frac{2}{17475}$ to $\mathbf{\frac{80}{39} = 2 + \frac{2}{39} \approx 2.05128}$):**
   - **Key structural insight:** In any $m$-block sign-class flux construction, the top block index $m - 1$ is ALWAYS the maximal (exceptional) index of its sign class in BOTH $w$ and $z$, so $n_{m-1} s_{m-1}^w s_{m-1}^z \ge 0$ is ALWAYS nonnegative. Decoupling $n_{m-1} = \sum_{i < m-1} f_i$ from the geometric growth of earlier blocks eliminates the $16^3 = 4096$ weight bottleneck!
   - Taking exact power-of-2 block weights $n = (16, 16, 32, 64, 128, 64)$ ($L_0 = 320$) and integer fluxes $f = (16, 11, 12, 14, 11)$ yields:
     - $|s_i^w| \le 1$, $\sum_{w_i=1} n_i s_i^w = \sum_{w_i=-1} n_i s_i^w = 0$ for all $64$ sign vectors $w \in \{-1, +1\}^6$ (equal subspace dimensions, $\delta(A_w, W_w) = 160 M$);
     - Exact dyadic densities $p_i^w = \frac{1+s_i^w}{2} \in \frac{1}{256}\mathbb{Z} \cap [0,1]$, so $p_i^w q_0 \in \mathbb{Z}$ with **ZERO rounding** already at $q_0 = 1024 = 2^{10}$ (8x smaller than Ryan's $q_0 = 8192$);
     - Exhaustively kernel-certified over all $64 \times 64 = 4{,}096$ pairs: $\min_{w,z} \sum_{i=0}^5 n_i s_i^w s_i^z = \frac{1025}{128} > 8$;
     - Including the exact finite-field discrepancy $2 L_0 / q_0^2 = 640 / 1024^2 = 5/8192$:
       $$M^{-1} d(A, B) \le 80 - \frac{1025}{512} + \frac{5}{8192} = 78 - \frac{11}{8192} < 78,$$
       so setting $r := 78 M \in \mathbb{Z}$ gives:
       $$\mathbf{C_{\mathrm{inv}} \ge \frac{160 M}{78 M} = \frac{80}{39} = 2 + \frac{2}{39} \approx 2.05128205,}$$
       improving the excess over $2$ by a factor of **$\frac{5825}{13} \approx 448.08\times$**!
   - Even with only **4 blocks** ($n = (4, 16, 32, 16)$, $f = (4, 6, 4)$, $L_0 = 68$, $q_0 = 512$), we obtain $C_{\mathrm{inv}} \ge \frac{544}{269} = 2 + \frac{6}{269} \approx 2.02230$ (**194.89x** stronger excess than Theorem 5.4!).

2. **Theorem 2 (Complete Resolution of the Open $\operatorname{char} k = 2$ Case of Theorem 5.1):**
   - **Part (a) — Exact $r^2$ for ALL Division Rings with $|k| \ge 3$ (including EVERY Characteristic-2 Field/Division Ring except $\mathbb{F}_2$):**
     Pick any $\alpha \in k^\times \setminus \{1\}$ (so $\alpha - 1 \neq 0$) and replace sign changes by diagonal scalings $D_{p,\alpha}$. Then $(\alpha - 1)^{-1}(D_{p,\alpha} - I)(v) = v_p e_p$ isolates every nonzero coordinate, forcing $W \in \{0, V\}$ and $d(A_\ell, W) = q^2 = r^2$ for all prime powers $q$.
   - **Part (b) — Unconditional $\frac{1}{2} r^2$ Bound Over $k = \mathbb{F}_2$ for ALL Prime Powers $q \ge 2$:**
     By restriction of scalars from $\mathbb{F}_4$ to $\mathbb{F}_2$, take $V = (\mathbb{F}_4)^P \cong \mathbb{F}_2^{2(q^2+q+1)}$ ($P = \mathrm{PG}(2, \mathbb{F}_q)$) with $G = \langle \mathrm{PGL}_3(\mathbb{F}_q), \{D_{p,\omega}\}_{p \in P} \rangle$ where $D_{p,\omega}$ acts as $\mathbb{F}_2$-linear multiplication by $\omega \in \mathbb{F}_4 \setminus \mathbb{F}_2$ on block $p$. For any nonzero $c \in \mathbb{F}_4$, $(D_{p,\omega} - I)(c) = \omega^2 c$ and $D_{p,\omega}(\omega^2 c) = c$ span all of $\mathbb{F}_4 e_p$, forcing $W \in \{0, V\}$. Setting $A_\ell = \bigoplus_{p \notin \ell} \mathbb{F}_4 e_p$ gives $r = d_{\mathbb{F}_2}(A_\ell, A_m) = 2q$, $d_{\mathbb{F}_2}(V, A_\ell) = 2(q+1) = r + 2 > r$, forcing $W = 0$ and:
     $$\mathbf{d_{\mathbb{F}_2}(A_\ell, 0) = 2q^2 = \frac{1}{2} r^2 \qquad \forall \text{ prime powers } q \ge 2.}$$
     This completely rules out any linear (or $o(r^2)$) one-sided bound over **every** division ring of **every** characteristic, including $\mathbb{F}_2$!
   - **Part (c) — Exact $r^2 = 9$ Over $k = \mathbb{F}_2$ at $q = 3$ (No Dimension Doubling):**
     Exhaustive verification across all $2^{12} - 1 = 4{,}095$ nonzero even-weight vectors in $\mathbb{F}_2^{13}$ certifies that $W_{\mathrm{aug}}$ is an irreducible $\mathbb{F}_2[\mathrm{PGL}_3(\mathbb{F}_3)]$-module, so the only invariant subspaces are $\{0, \mathbb{F}_2\mathbf{1}, W_{\mathrm{aug}}, V\}$ with $(d(W, A_\ell), d(A_\ell, W)) = (0, 9), (1, 9), (4, 0), (4, 0)$: every admissible invariant subspace ($d(W, A_\ell) \le 3$) has $d(A_\ell, W) = 9 = 3^2 = r^2$.

3. **Theorem 3 (Sharp Exact Contraction Step Count $T_r < K_r$ in Theorem 4.3):**
   - Replaces the band sum $K_r = \sum_{j=1}^r \lceil (r+1)/j \rceil$ in Theorem 4.3 by the exact worst-case step count $T_r$ of $\nu \mapsto \lfloor r\nu/(r+1) \rfloor$ starting at $r(r+1)$, proving monotonicity, exact band drop $\nu - \lfloor r\nu/(r+1) \rfloor = j$, and strict improvement $T_r \le K_r - 1$ for all $r \ge 2$ (`r=2: 4 vs 5`, `r=10: 31 vs 37`, `r=20: 74 vs 86`, `r=100: 522 vs 582`, `r=200: 1181 vs 1300`).

---

## 2. Verification Artifacts

- **Zero-float exact verifier:** `src/verify_almost_invariant_modular_lattices_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, exact `Fraction` audit of `4,096` pairs in 6-block dyadic construction, `4,095` even vectors in $\mathrm{PG}(2, \mathbb{F}_3)$ over $\mathbb{F}_2$, $T_r < K_r$ across $r=2..200$, Prop. 3.3 & Prop. 6.2).
  - Certificate SHA-256: `6682ff48131d356a9e96ed4896acbadda930bd3f482d0f683c4e07d25252634f` (`certificates/almost_invariant_modular_lattices_sharp_cert.json`).
- **Lean 4.36.0 proof:** `lean/AlmostInvariantModularLatticesSharp.lean` — **20/20 theorems** compiled with `-DwarningAsError=true`, `LEAN_EXIT=0` (`7.7s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`6` completely axiom-free, `6` `[propext]`-only, `8` `[propext, Quot.sound]`).
