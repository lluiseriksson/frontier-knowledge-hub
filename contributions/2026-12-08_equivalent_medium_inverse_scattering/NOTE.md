# Cycle #1464 — Equivalent-Medium Approach to Inverse Obstacle Scattering with a Single Incident Wave

- **Source:** [arXiv:2612.07683](https://arxiv.org/abs/2612.07683) (`math.NA`, `main.tex`)
- **Authors:** Siya Wang, Juan Liu (Jinan University)
- **Domain:** Inverse Scattering / Partial Differential Equations & Fourier-PINN Numerical Reconstruction

## Core Exact Theorems Verified
1. **Multiphasic Obstacle Disjointness & Boundary Partition (Section 2):** Multiple disjoint bounded $C^2$ obstacles $D = \bigcup_{j=1}^N D_j$ ($\overline D_{j_1} \cap \overline D_{j_2} = \emptyset$) partition into $\mathcal{I}_S \sqcup \mathcal{I}_H \sqcup \mathcal{I}_I$ (sound-soft Dirichlet, sound-hard Neumann, and impedance $\partial_\nu u + ik\lambda_j u = 0$ with $\mathrm{Re}\,\lambda_j \ge \lambda_0 > 0$).
2. **Intersection Guarantee with Every Obstacle Component (Lemma 3.1 & Theorem 3.2):** If an equivalent penetrable contrast $(1 - n)$ supported in $D_1$ reproduces the far-field pattern $u_1^\infty = u_2^\infty$ from a single incident wave at wavenumber $k > 0$ (non-resonant for Dirichlet/Neumann components), then $\overline D_1 \cap \overline D_{2,j} \neq \emptyset$ for every connected component $j = 1,\dots,N$.
3. **Constructive Equivalent-Medium Existence (Theorem 3.4, Eq. 518):** Extending $u^s \in H^2(B_R \setminus \overline D)$ to $v = (E u^s)|_{B_R} \in H^2(B_R) \hookrightarrow C(\overline{B_R})$ with bound $M = \max_{\overline D}|v|$ and taking plane-wave amplitude $A > M$ ensures $|\widetilde u(x)| \ge A - |v(x)| \ge A - M > 0$ on $\overline D$. Defining
   $$n(x) = 1 - \frac{\Delta v(x) + k^2 v(x)}{k^2 \widetilde u(x)} \quad (x \in D), \qquad n(x) = 1 \quad (x \in \mathbb{R}^2 \setminus D)$$
   yields exact Helmholtz equivalence $\Delta \widetilde u + k^2 n \widetilde u = 0$ a.e. in $\mathbb{R}^2$ with $\mathrm{ess\,supp}(1 - n) \subset \overline D$ and identical far-field pattern $u^\infty$.
