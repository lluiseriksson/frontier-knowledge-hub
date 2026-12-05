# L-packet Multiplicity and Integral Structure in the K-Theory of Real Inner Forms (arXiv:2608.02461)

- **Authors:** Xinan Dai, Kuok Fai Chao, *L-packet Multiplicity and Integral Structure in the $K$-Theory of Real Inner Forms*, arXiv:2608.02461 (`math.KT`, `math.RT`, `math.OA`).
- **Core Results:**
  1. **Stable Orbital Trace vs. L-packet Transfer:** Defines $\mathcal{C}_G : K_0(C_r^* G) \to R(G_c)$ (recognizing a stable elliptic orbital trace as a compact virtual character) and $\mathcal{J}_G : R(G_c) \to K_0(C_r^* G)$ (mapping compact irreducibles to signed $L$-packet classes), proving
     $$\mathcal{C}_G \mathcal{J}_G = [W_G : W_K]\,\mathrm{id}_{R(G_c)}.$$
  2. **Integral Splitting Obstruction Exact Sequence:** Setting $S_G = \operatorname{im}\mathcal{J}_G$ and $U_G = \ker\mathcal{C}_G$, establishes the short exact sequence
     $$0 \longrightarrow S_G \oplus U_G \longrightarrow K_0(C_r^* G) \longrightarrow R(G_c) / [W_G : W_K] R(G_c) \longrightarrow 0,$$
     showing $L$-packet transfer is integral on $S_G$ while the full $K_0$-projection requires inverting the $L$-packet cardinality $|W_G/W_K|$.
  3. **Explicit Weyl Index Obstructions:** In rank-one $\mathrm{SL}(2,\mathbb{R})$, $|W_G/W_K| = 2$ gives a $(\mathbb{Z}/2\mathbb{Z})[s]$ defect; for symplectic inner forms $\mathrm{Sp}(p,q)$, $[W_G:W_K] = \binom{p+q}{p}$, generating arbitrary odd obstruction primes.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_l_packet_integral_splitting.py`) checking $\mathcal{C}_G \mathcal{J}_G = m\cdot \mathrm{id}$, exact sublattice cokernel isomorphism $K_0 / (S_G \oplus U_G) \cong R(G_c) / m R(G_c)$, and exact $\mathrm{Sp}(p,q)$ Weyl index $\binom{p+q}{p}$ divisibility across $(p,q)$ families.
  - Axiom-free Lean 4.36.0 formalization (`LPacketIntegralSplitting.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
