# Finite Groups with No Two Normal Subgroups of Equal Order (`arXiv:2611.36043`)

- **Paper:** Angsuman Das, *Finite groups with no two normal subgroups of the same order* (`arXiv:2611.36043`).
- **Core Classification & Obstruction Results:**
  1. **Property $\mathcal{D}$ Definition & Squarefree Criterion (`sec:conclusion`):**
     A finite group $G$ has property $\mathcal{D}$ iff distinct normal subgroups have distinct orders ($H, K \trianglelefteq G, |H|=|K| \implies H=K$). Every group of order $n$ satisfies $\mathcal{D}$ iff $n$ is squarefree; whenever $p^2 \mid n$, $\mathbb{Z}_p \times \mathbb{Z}_p \times \mathbb{Z}_{n/p^2}$ exhibits $p+1 \ge 3$ normal subgroups of order $p$.
  2. **Minimal-Normal Lifting Outside Hall Extensions (`thm:minimal-normal`, `rem:minimal-normal`):**
     If $N \trianglelefteq G$ is minimal normal, $G/N \in \mathcal{D}$, and normal subgroups $K$ with $K \cap N = 1$ have pairwise distinct orders none divisible by $|N|$, then $G \in \mathcal{D}$. For $G = \mathbb{Z}_2 \times A_5$ ($|G|=120$), neither $Z$ ($|Z|=2$, index $60$) nor $A_5$ ($|A_5|=60$, index $2$) is a Hall subgroup, yet taking $N=A_5$ yields trivial-intersection normal subgroups $\{1, Z\}$ of orders $1, 2$ ($60 \nmid 1, 2$), certifying $\mathbb{Z}_2 \times A_5 \in \mathcal{D}$.
  3. **Frobenius Infinite Non-Supersolvable Families (`thm:frobenius`, `ex:frobenius`):**
     A Frobenius group $G = F \rtimes H$ with minimal normal kernel $F$ has property $\mathcal{D}$ iff $H$ has property $\mathcal{D}$ (e.g. whenever every Sylow subgroup of $H$ is cyclic): $A_4 \cong \mathbb{Z}_2^2 \rtimes \mathbb{Z}_3$, $\mathbb{Z}_3^2 \rtimes \mathbb{Z}_4$, $\mathbb{Z}_2^3 \rtimes \mathbb{Z}_7$, $\mathbb{Z}_3^2 \rtimes \mathbb{Z}_8$, $\mathbb{Z}_5^2 \rtimes \mathbb{Z}_3$, $\mathbb{Z}_2^4 \rtimes \mathbb{Z}_5$, and $\mathrm{AGL}(1, q) \cong \mathbb{F}_q \rtimes \mathbb{F}_q^*$ for non-prime $q$.
  4. **SmallGroups Census ($|G| < 200$):**
     Exactly $30$ non-supersolvable property-$\mathcal{D}$ groups exist below order $100$ and $88$ below order $200$; exactly six are non-solvable: $A_5$ ($60$), $\mathrm{SL}(2,5)$ ($120$), $S_5$ ($120$), $\mathbb{Z}_2 \times A_5$ ($120$), $\mathrm{PSL}(3,2)$ ($168$), and $\mathrm{GL}(2,4)$ ($180$).
- **Artifacts:**
  - Exact group/subgroup verifier: `verify_finite_groups_property_d_sylow.py`
  - Zero-axiom Lean 4 formalization: `FiniteGroupsPropertyDSylow.lean`
