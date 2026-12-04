# Construction Inversion in $M(2)_n$, False Lemma 2.6, Planar $Q_3$ Counterexample & Constructive Lean 4 Audit of Maffucci's *Polyhedra with Given Automorphism Group and Minimal Vertices* (`arXiv:2612.05817`)

- **Paper:** Riccardo W. Maffucci (Università di Torino), *The polyhedra with given automorphism group and minimal number of vertices*, `arXiv:2612.05817` (`math.CO`, Dec 2026)
- **Verification:** Pure-stdlib zero-float exact verifier [`verify_polyhedra_min_aut.py`](src/verify_polyhedra_min_aut.py) (`OVERALL: ALL PASS`, `11084 ms`, SHA-256 `cda5a9011d161bed718a5940e65b83640928b14bbb0c10f759aa90d6d92f307c`) + 20-theorem zero-dependency constructive Lean 4.36.0 proof [`PolyhedraMinAut.lean`](lean/PolyhedraMinAut.lean) (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Executive Summary

We independently audited Riccardo W. Maffucci (`arXiv:2612.05817`) and uncovered **four concrete mathematical/construction errors (`F1`–`F4`)** — most critically, that the **explicit construction of the minimal $\mathbb{Z}_n$-polyhedron family $M(2)_n$ ($4 \mid n$) in Proposition 4.2 (line 675) is completely inverted**, producing a **non-$3$-connected graph with dihedral symmetry $\mathbb{D}_n$** instead of a $\mathbb{Z}_n$-polyhedron — together with **exact constructive repairs** and a **complete positive verification of Appendix B Table 2 and $L_n / M(1)_n$ (`F5`)**.

## Findings & Exact Repairs

### F1 (Critical Construction Inversion in Proposition 4.2, Line 675 — $M(2)_n$ Is Neither $3$-Connected Nor $\mathbb{Z}_n$-Symmetric as Written!)
- **Paper (lines 673–675):** Starts from $V = U \cup U' \cup \{v, w\}$ ($|V| = 2n + 2$, $4 \mid n$) with $v \sim u_{\text{odd}}, u'_{\text{even}}$, $w \sim u_{\text{even}}, u'_{\text{odd}}$, and matching $u_i u'_i$, claims this base graph has $4n$ edges, then defines **$M(2)_n$ ("First option")** by adding only the $U$-cycle ($s = 1$, $\langle U \rangle = C_n$, $\langle U' \rangle = \overline{K_n}$), while **discarding "Third and final option"** ($s = 2$ with $u_i u'_{i-1}$ plus the $U$-cycle) as the *"gyroelongated $n$-bipyramid, of automorphism group $\mathbb{D}_n$"*.
- **Universal Refutation (`T2`, `T3`, `T7`):**
  1. The base graph has **$3n$ edges** (not $4n$), and every vertex of $U \cup U'$ has degree $2$.
  2. **Option 1 (claimed $M(2)_n$)** has $|E| = 4n$ and **$\deg(u'_i) = 2 < 3$** — it is **NOT $3$-connected (NOT even a polyhedron!)**, AND for every even $n \ge 4$ the reflection $\psi(u_i) = u_{-i}, \psi(u'_i) = u'_{-i}, \psi(v) = v, \psi(w) = w$ preserves every edge, yielding **$\mathrm{Aut} = \mathbb{D}_n$ (order $2n$, non-cyclic)** instead of $\mathbb{Z}_n$!
  3. **Option 2** ($s = 2$ only, $|E| = 4n$) has $|\mathrm{Aut}| = 2n$ ($\mathbb{D}_n$), **not** $2\mathbb{D}_n$ (order $4n$).
- **Exact Constructive Repair (`T4`, `T8`–`T10`):** **Option 3** ($s = 2$ edges $u_i u'_i, u_i u'_{i-1}$ plus the $U$-cycle ONLY: $|V| = 2n + 2$, $|E| = 5n$, $|F| = 3n$) is **NOT** the gyroelongated $n$-bipyramid (which requires *both* the $U$-cycle and $U'$-cycle, $|E| = 6n$, $\mathrm{Aut} = \mathbb{D}_n$). Option 3 is $3$-connected, admits an explicit orientable genus-$0$ spherical face decomposition into $2n$ triangles and $n$ quadrangles ($V - E + F = 2$, certified for $n = 4, 8, 12$), and has **$\mathrm{Aut} = \mathbb{Z}_n$ (cyclic of order $n$)** — it is the **true unique minimal polyhedron $M(2)_n$**!

### F2 (False Lemma 2.6, Line 364 — Missing "in $\langle U \rangle$" Hypothesis)
- **Paper (line 364):** States *"Let $G$ be a polyhedron, and $U$ an orbit consisting of vertices of degree at least $3$. Then $\mathrm{Aut}(G)$ is a subgroup of $\mathrm{Aut}(\langle U \rangle)$."*
- **Refutation & Repair (`T11`):** Every vertex of every polyhedron has $\deg_G(u) \ge 3$ automatically! Explicitly refuted by the square pyramid $W_4$ ($U = \{\text{apex}\}$, $\deg_{W_4} = 4 \ge 3$, $|\mathrm{Aut}(W_4)| = 8 > 1 = |\mathrm{Aut}(K_1)|$) and the $5$-bipyramid $B_5$ ($U = \{N, S\}$, $\deg_{B_5} = 5 \ge 3$, $|\mathrm{Aut}(B_5)| = 20 > 2 = |\mathrm{Aut}(\overline{K_2})|$). The true hypothesis (used silently on line 368) is **$\deg_{\langle U \rangle}(u) \ge 3$**. (Also notes line 353 typo "$G$ fixes" for "$\varphi$ fixes".)

### F3 (False Exclusion of $b \equiv -a \pmod n$ in Propositions 4.1 & 4.2, Lines 596, 656, 662)
- **Paper (lines 596, 656, 662):** Claims $b \neq \pm a \pmod n$ for the $3$-regular bipartite orbit graph $G_0$, and claims *"$c \equiv 0$ leads to $b \equiv \pm a$, impossible"*.
- **Planar Counterexample & Repair (`T5`, `T12`):** At $n = 4, a = 1, b = 3 \equiv -1 \pmod 4$, $G_0$ is the **planar $3$-regular bipartite $3$-cube $Q_3$** (`8` vertices, `12` edges, `6` $4$-cycle faces)! Contracting $u_i u'_i$ yields **$2$-regular $C_4$** (NOT a $4$-regular antiprism!). Moreover, whenever $b \equiv -a \pmod n$, setting **$c = 0$ immediately produces the reflection $\psi(u_i) = u_{-i}, \psi(u'_i) = u'_{-i} \in \mathrm{Aut}(G_0)$** because $\{0, a, -a\}$ is already negation-symmetric!

### F4 (Vertex/Edge Count Error in Proposition 5.3, Lines 857 & 859 — $6K_1$ vs $6K_2$)
- **Paper (lines 857 & 859):** Lists $\langle U \rangle \simeq 6K_1$ for a $12$-vertex orbit $U$ and writes $|E(G)| = 30$ (with $|E(G_0)| = 24$).
- **Repair (`T13`):** $6K_1$ has only `6` vertices and `0` edges; the unique $1$-regular graph on `12` vertices giving $24 + 6 = 30$ edges ($14$ faces) is **$6K_2$**.

### F5 (Positive Verification of Appendix B Table 2, $L_n / M(1)_n$ & Section 5 Arithmetic)
- Exhaustively enumerated all Hamiltonian outerplanar graphs (non-crossing polygon dissections) on $p = 4$ (`3`), $p = 5$ (`11`), and $p = 6$ (`45`, Schroeder numbers `T14`–`T16`), certifying Table 2's exact realizations $H_1$ ($\mathbb{Z}_1$, unique among 12 labelings), $H_2, H_2'$ ($\mathbb{Z}_2$), and the diamond ($\mathbb{D}_2$) (`T17`).
- Certified $L_n$ ($\mathrm{Aut} = \mathbb{Z}_n$) and $M(1)_n$ ($3n$ vertices, $6n$ edges, $3$-connected, $\mathrm{Aut} = \mathbb{Z}_n$) for $n = 3, 4, 5, 6$ (`T18`–`T19`), and verified Section 5's $2\mathfrak{A}_4$ Diophantine uniqueness ($12a + 8b = 72 \implies a = 4, b = 3$; $2x + y = 24 \implies (x,y,z) \in \{(6,12,0), (12,0,6)\}$, `T6`).
