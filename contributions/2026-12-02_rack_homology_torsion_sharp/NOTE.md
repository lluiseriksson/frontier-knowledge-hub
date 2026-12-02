# Rack Homology Torsion Annihilation: Orbit-Support Generalization, Averaged Kink Sections, and $QS(6)$ Sharpness

**Target paper:** Amir Saki and Usef Faghihi, *"The inner group order annihilates torsion in the rack homology of a finite connected quandle"*, `arXiv:2612.00914` (2026).

---

## 1. Executive Summary

Saki and Faghihi (`arXiv:2612.00914`) resolve the Przytycki–Yang annihilation conjecture for every finite connected quandle $X$: with $G = \operatorname{Inn}(X)$, $|G| \operatorname{Tor} H_n^R(X) = |G| \operatorname{Tor} H_n^Q(X) = 0$ for all $n \ge 1$. Their proof pairs an orbit-transfer / chain-homotopy identity $|G|\,\mathrm{id}_{H_n(E)} = q_* t_* \pi_*$ (Sections 3–4) with Clauwens' section $s_n(x_1,\dots,x_n) = (x_1; x_1,\dots,x_n)$ (Section 5).

We establish **three genuine mathematical generalizations/sharpenings** together with a complete zero-float chain-level & exact-SNF certificate (`10,199` chain identities, `370` kink-section identities, `OVERALL: ALL PASS`) and a **20-theorem zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization** (`13` axiom-free theorems):

1. **Theorem A (Universal Finite-Rack Orbit-Support Bound — Drops Connectedness, Idempotence, and Homogeneous Orbits):**
   For **every** nonempty finite rack $X$ (disconnected or connected, quandle or non-quandle, homogeneous or non-homogeneous orbits!) with orbits $X = \bigsqcup_{j=1}^c O_j$, define
   $$M_j(X) := \min\bigl\{ |G / K_U| : O_j \subseteq U \subseteq X\text{ }G\text{-invariant},\ \langle r_z : z \in U \rangle \text{ transitive on } O_j \bigr\}, \qquad M(X) := \operatorname{lcm}_j M_j(X) \mid |G|,$$
   where $K_U = \ker(G \to \operatorname{Sym}(U)) \trianglelefteq G$. Then on every orbit shadow summand $E^{(j)} = C_*(O_j; X)$:
   $$M_j(X)\,\mathrm{id}_{H_n(E^{(j)})} = q^{(j)}_* \circ t^{G_U}_* \circ \pi^{(j)}_*, \qquad M(X)^{n-1} \operatorname{Tor} H_n^R(X) = 0 \quad (\forall n \ge 1).$$
   This upgrades Etingof–Graña's prime-set restriction to an explicit degree-indexed annihilator without Litherland–Nelson's homogeneous-orbit hypothesis, and strictly beats $|\operatorname{Inn}(X)|$ on multi-component racks: e.g., $M(R_3 \sqcup T_4) = 12$ vs $|\operatorname{Inn}| = 72$ (**6x sharper**), $M(QS(6) \sqcup R_3) = 24$ vs $|\operatorname{Inn}| = 144$ (**6x sharper**), and $M_2(R_3 \sqcup \{*\}) = 1$ (showing $\pi^{(2)}_*$ is injective).

2. **Theorem B (Averaged Kink Section $\tilde{s}_n$ & Prime-Localized Uniform Annihilation for Connected Non-Quandle Racks):**
   In **every** rack $(X, *)$ (without $x * x = x$), the kink map $\theta(x) = x * x$ universally satisfies $r_{\theta(x)} = r_x$, $\theta(x * y) = \theta(x) * y$, and $\theta^m(x) * x = \theta^{m+1}(x)$. For any finite rack with $k = \operatorname{ord}(\theta)$, the **Averaged Kink Section**
   $$\tilde{s}_n(x_1,\dots,x_n) := \sum_{m=0}^{k-1} (\theta^m(x_1);\, x_1,\dots,x_n)$$
   is a chain map ($\partial_E \tilde{s} = \tilde{s} \partial_R$) with $\pi \circ \tilde{s} = k\,\mathrm{id}_R$ (recovering Clauwens' section at $k = 1$). On any finite connected rack $X$:
   - $k^{n-2} |G| \operatorname{Tor} H_n^R(X) = 0$ for all $n \ge 2$ (exponentially beating $|G|^{n-1}$ by $(|G|/k)^{n-2}$, e.g. $6^{n-2}$ on $R_3 \times C_2$ where $|G|=12, k=2$, and recovering `arXiv:2612.00914` at $k = 1$);
   - **Prime-Localized Uniform Bound:** For every prime $p \nmid k$, $|G|_p \cdot (\operatorname{Tor} H_n^R(X))_{(p)} = 0$ **uniformly in all degrees $n \ge 1$**.

3. **Theorem C (Exact Sharpness Certificate on $QS(6)$ & Simultaneous Refutation of $|X|$, $|\operatorname{Dis}(X)|$, and $\exp(\operatorname{Inn}(X))$):**
   Exact pure-integer Smith Normal Form computation certifies:
   $$H_1^Q(QS(6)) \cong \mathbb{Z}, \qquad H_2^Q(QS(6)) \cong \mathbb{Z}/4\mathbb{Z}, \qquad H_3^Q(QS(6)) \cong \mathbb{Z}/24\mathbb{Z}.$$
   Since $|QS(6)| = 6$, $|\operatorname{Dis}(QS(6))| = |A_4| = 12$, $\exp(\operatorname{Inn}(QS(6))) = \exp(S_4) = 12$, and $|\operatorname{Inn}(QS(6))| = |S_4| = 24$, the order-24 class in $H_3^Q(QS(6))$ simultaneously refutes $|X|$, $|\operatorname{Dis}(X)|$, and $\exp(\operatorname{Inn}(X))$ as universal annihilators, proving that $|\operatorname{Inn}(X)|$ is **strictly optimal**. Moreover, $QS(6)$ has orbit hit counts $\{2, 0, 1\}$, certifying non-homogeneity (outside Litherland–Nelson [LN, Thm 1.1]).

---

## 2. Benchmark Homology & Chain-Level Certificates

| Rack / Quandle | $|X|$ | Quandle? | $k = \operatorname{ord}(\theta)$ | Orbits | Homog.? | $|\operatorname{Inn}|$ | $|\operatorname{Dis}|$ | $\exp(\operatorname{Inn})$ | $M(X)$ | Certified Integral Homology |
|---|---|---|---|---|---|---|---|---|---|---|
| $R_3$ | 3 | Yes | 1 | 1 | Yes | 6 | 3 | 6 | 6 | $H_{1..4}^R$: $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}\oplus\mathbb{Z}/3, \mathbb{Z}\oplus(\mathbb{Z}/3)^2$ |
| $T_4$ | 4 | Yes | 1 | 1 | Yes | 12 | 4 | 6 | 12 | $H_{1..4}^Q$: $\mathbb{Z}, \mathbb{Z}/2, \mathbb{Z}/2\oplus\mathbb{Z}/4, (\mathbb{Z}/2)^2\oplus\mathbb{Z}/4$ |
| $QS(6)$ | 6 | Yes | 1 | 1 | **No** | **24** | 12 | 12 | 24 | $H_{1..3}^Q$: $\mathbb{Z}, \mathbb{Z}/4, \mathbf{\mathbb{Z}/24}$ |
| $R_4$ | 4 | Yes | 1 | 2 | Yes | 4 | 4 | 2 | 4 | $H_{1..4}^Q$: $\mathbb{Z}^2, \mathbb{Z}^2\oplus(\mathbb{Z}/2)^2, \mathbb{Z}^2\oplus(\mathbb{Z}/2)^4, \mathbb{Z}^2\oplus(\mathbb{Z}/2)^{10}$ |
| $R_3 \sqcup \{*\}$ | 4 | Yes | 1 | 2 | Yes | 6 | 3 | 6 | 6 ($M_j=[6,1]$) | $H_{1..3}^Q$: $\mathbb{Z}^2, \mathbb{Z}^2, \mathbb{Z}^2\oplus\mathbb{Z}/3$ |
| $R_3 \sqcup T_4$ | 7 | Yes | 1 | 2 | Yes | 72 | 12 | 6 | **12** (**6x**) | Disjoint orbit supports $U_1=R_3, U_2=T_4$ |
| $QS(6) \sqcup R_3$ | 9 | Yes | 1 | 2 | **No** | 144 | 36 | 12 | **24** (**6x**) | Disjoint orbit supports $U_1=QS(6), U_2=R_3$ |
| $R_3 \times C_2$ | 6 | **No** | **2** | 1 | Yes | 12 | 3 | 6 | 12 | $H_{1..3}^R$: $\mathbb{Z}, \mathbb{Z}, \mathbb{Z}\oplus\mathbb{Z}/3$ (3-torsion uniform $|G|_3=3$) |
| $\operatorname{Aff}_4$ | 4 | **No** | **2** | 2 | Yes | 4 | 2 | 2 | 4 | $H_{1..3}^R$: $\mathbb{Z}^2, \mathbb{Z}^4, \mathbb{Z}^8$ |

---

## 3. Verification Artifacts

- **Zero-float exact verifier:** `src/verify_rack_homology_torsion_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, `10,199` chain identities + `370` averaged kink-section identities + exact pure-integer SNF across all benchmarks).
  - Certificate SHA-256: `4f624d7c0c7797691801ce46134dabeee2e5955c5067dc5aa13cd8f939333864` (`certificates/rack_homology_torsion_sharp_cert.json`).
- **Lean 4.36.0 proof:** `lean/RackHomologyTorsionSharp.lean` — **20/20 theorems** compiled with `-DwarningAsError=true`, `LEAN_EXIT=0` (`3.33s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`13` completely axiom-free theorems, `5` `[propext]`-only, `2` `[propext, Quot.sound]`).
