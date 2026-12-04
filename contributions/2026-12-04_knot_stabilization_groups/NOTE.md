# Exact Zero-Float Verification of `arXiv:2612.06088` — Topological Stabilization and Algebraic Unknotting Numbers of $2$-Knots

Source paper: `arXiv:2612.06088` (`inequalities_2_knots_partI_v26.tex`, Michał Jabłoński, *Topological stabilization and algebraic unknotting numbers of $2$-knots*).

## Verified Statements and Exact Finite-Group / Algebraic Implementations

1. **Binary Icosahedral Group $I^* \cong \mathrm{SL}(2, 5)$ & Table `tab:sl25-witnesses` (`cor:selfsums`, `prop:coprime-cw-quotient`)**
   - Built all $120$ elements of $\mathrm{SL}(2, 5)$ over $\mathbb{F}_5$, verifying the Cayley--Hamilton trace-to-order correspondence ($\operatorname{tr}(x) \in \{0, -1, 1, 2, -2\} \leftrightarrow \operatorname{ord}(x) \in \{4, 3, 6, 5, 10\}$) across all $118$ noncentral elements and verifying that every noncentral element normally generates all of $I^*$.
   - Checked every witness matrix $(g, u, u^{-1}gu, \delta_u)$ in Table `tab:sl25-witnesses` ($\tau^2 T(3,5)$, $\tau^3 T(2,5)$, $\tau^5 T(2,3)$), confirming coprime order pairs $(3,5)$, $(3,4)$, and $(5,6)$ and verifying the nontrivial extra-commutator example of Section 6 ($\kappa_{u_1} = -I, \kappa_{u_2} = I$).

2. **Prism Family $G_n = (Q_8 \times C_n) \rtimes_\varphi \langle t \rangle$ (`prop:prism-handle-quotients`, `ex:prism`)**
   - Constructed exact semidirect monodromy groups for odd $n \in \{3, 5, 7, 9, 15\}$ ($|H| = 8n$).
   - Computed $\delta_h = h^{-1}\varphi(h)$, $\kappa_h = \varphi(\delta_h)\delta_h^{-1}$, and their $\varphi$-invariant normal closures via BFS across all $8n$ chords, confirming $H/\operatorname{Ncl}_\varphi(\delta_h) \cong H/\operatorname{Ncl}_\varphi(\kappa_h)$ with size $8 \gcd(n, a)$ ($q \in \{\pm 1\}$) vs $\gcd(n, a)$ ($q \notin \{\pm 1\}$).
   - Verified Burnside fixed/inverted counts $(8n,2), (2,2n), (2n,2), (8,2n), (2n,2), (2,2n)$ ($j=0\dots 5$), total coherent handle count $\frac{3(n+1)}{2}$, and cyclic-complement count $\frac{\phi_{\mathrm{E}}(n)}{2}$ (`n=7 => 12` classes, `3` unknotting).

3. **Meridional Rank Generation & Outer-Involution Counterexample (`prop:rank-finite`, `rem:rank-meridian`, `ex:E0`)**
   - Verified $S_4$ ($|G|=24$) and $A_5$ ($|G|=60$) generator witnesses from Section 4, plus exhaustive failure of outer-involution `(12)` pairs to generate $A_5$, and the $E_0 = \tau^2 T(2,3) \# \tau^3 T(2,3)$ chord generation in $Q_8 * C_3$.

4. **Cocycle Identity & Braids (`thm:merge`, `lem:crossing-distance`)**
   - Verified $\delta_{uv} = v^{-1}\delta_u v \cdot \delta_v$ across full $H \times H$ group products and confirmed the $3$-strand braid conjugation chains mapping $T(3,4) \to T(2,5)$ and $T(3,5) \to T(2,7)$ after a single crossing change.

## Machine-Checked Artifacts
- Pure-stdlib exact integer/group verifier: [`verify_knot_stabilization_groups.py`](verify_knot_stabilization_groups.py)
- Machine-readable certificate: [`cert_knot_stabilization_groups.json`](cert_knot_stabilization_groups.json)
- Constructive Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`): [`TwoKnotStabilization.lean`](TwoKnotStabilization.lean)
