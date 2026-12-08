# Cycle #1451 — Groups with Two Distinct Irreducible Isaacs $\pi$-Partial Character Degrees

- **Source:** [arXiv:2612.07769](https://arxiv.org/abs/2612.07769) (`math.GR`, `main-16.tex`)
- **Authors:** Kaveh Dastouri (BICMR, Peking University), Mohsen Ghasemi (Urmia University)
- **Domain:** Finite Group Representation Theory / Isaacs $\pi$-Partial Characters

## Core Exact Theorems Verified
1. **Theorem A (Monomiality / $M_\pi$-Group):** For any finite $\pi$-separable group $G$ with $\operatorname{cd}_\pi(G) = \{1, m\}$ ($m > 1$), every $\varphi \in I_\pi(G)$ is monomial; hence $G$ is an $M_\pi$-group.
2. **Proposition (Mixed Case $m_\pi > 1, m_{\pi'} > 1$):** Letting $\sigma = \{p \in \pi : p \mid m\}$, $G$ has a normal Hall $\sigma'$-subgroup $K = \bigcap_{p \in \sigma} K_p$ with abelian $\sigma$-factor $G/K$. By partial-Clifford $m = e t \cdot \theta(1)$ with $e t \mid |G:K|$ ($\sigma$-number) and $\theta(1) \mid |K|$ ($\sigma'$-number), coprimality forces $\theta(1) = m_{\sigma'} = m_{\pi'}$.
3. **Permutation Character Decomposition Rule:** For $\varphi = \lambda^G$ with $\lambda(1) = 1$, $|G:H_\varphi| = m$, the induced trivial partial character $(1_{H_\varphi})^G$ has degree $m$ and contains $1_G$. Any nonlinear constituent ($=m$) would force degree $\ge 1 + m > m$, so all constituents are linear and $(1_{H_\varphi})^G$ vanishes identically on $G'_\pi$.
4. **Theorem B ($\pi$-Length Bound $l_\pi(G) \le 2$ & Sharpness):** After modding out $O_{\pi'}(G)$, setting $C = G' \cap \bigcap_{\varphi(1)=m} \operatorname{core}_G(H_\varphi)$ gives an explicit normal $\pi$-series $1 \trianglelefteq C \trianglelefteq A \trianglelefteq G$ of factor types $(\pi, \pi', \pi)$, hence $l_\pi(G) \le 2$ and $G$ is $\pi$-solvable. Sharpness is realized by $S_4$ with $\pi = \{2\}$, $\operatorname{cd}_{\{2\}}(S_4) = \operatorname{IBr}_3^{\mathrm{deg}}(S_4) = \{1, 3\}$, and $1 \trianglelefteq V_4 \trianglelefteq A_4 \trianglelefteq S_4$.
5. **Counterexample Contrast:** $A_5$ ($|A_5|=60$, $\operatorname{cd}(A_5)=\{1,3,4,5\}$, $|\operatorname{cd}(A_5)|=4$) confirms $3$ is the sharpness ceiling for solvability/$\pi$-solvability.
