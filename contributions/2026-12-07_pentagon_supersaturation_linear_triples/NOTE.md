# arXiv:2612.07047 (`math.CO`) — Pentagon Supersaturation Beyond the Mubayi–Solymosi Bound

- **Title:** Pentagon supersaturation beyond the Mubayi–Solymosi bound
- **Authors:** Liping Zhang, Buze Guo, Qinghai Liu, Jinze Hu, Menghan Ma, Yanmei Hong (Fuzhou University)
- **arXiv ID:** `2612.07047`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Disproof of Mubayi–Solymosi Conjectured Order (`thm:lower`):** For any $n$-vertex linear triple system with $m$ edges in the asymptotic range $n^{3/2} \ll m \ll n^2$, the minimum loose pentagon count satisfies $F(n,m) / (m^6/n^7) \to \infty$, refuting the conjectured tight $\Theta(m^6/n^7)$ scaling.
2. **Rooted Auxiliary Graph & $P_4$ Reduction (`eq:prune`, `lem:root-path`):** Partitioning shadow $G = \partial H$ edges into $m$ triangles gives $3m$ shadow edges ($d = 6m/n$). Pruning vertex $v$ and degree-$<64$ vertices from $F_v$ to form cores $K_v$ loses at most $2nd + 128n^2$ degree sum across $(v, x)$ and satisfies $\sum_{v \in V(G)} \mathrm{hom}(P_4, K_v) \le 40 N_5(H)$.
3. **Generalized Hexagon Upper Construction (`thm:upper`):** For $n^{3/2} \le m \le n^2/100$ and $R = n^2/m$, embedding progression-free linear triple systems inside generalized hexagon lines and taking a Latin square blowup achieves $N_5(H) \le C (m/n)^5 R^{-3/5} \exp(C\sqrt{\log R})$.

## Verification Artifacts
- Exact Python verifier: `verify_pentagon_supersaturation_linear_triples.py` (pure stdlib zero-float generator of the explicit $\mathbb{Z}/s\mathbb{Z}$ linear triple system with $n=3s, m=s^2$, verifying pairwise intersection $\le 1$, shadow degree $d=6m/n$, involution $f(x,y)$ on $N_G(x)$, core pruning inequality $\sum(b-k) \le 2nd + 128n^2$, and exact loose pentagon vs $\sum_v \mathrm{hom}(P_4, K_v) \le 40 N_5(H)$ inequality).
- Formal Lean 4.36.0 module: `lean/PentagonSupersaturationTriples.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
