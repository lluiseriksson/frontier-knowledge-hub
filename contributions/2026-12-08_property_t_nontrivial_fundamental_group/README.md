# Property (T) $\mathrm{II}_1$ Factors with Nontrivial Fundamental Groups (`arXiv:2612.11177`)

- **Paper:** *Examples of property (T) $\mathrm{II}_1$ factors with nontrivial fundamental groups* — Yuhei Suzuki (`math.OA`, `math.GR`).
- **Core results verified:**
  1. **Shift-quotient ring algebra (`Lemma 2.1`):** On $C = \bigoplus_{n\in\mathbb Z} k \oplus \bigoplus_{m\le -1} k$ over a prime field $k=\mathbb F_p$ with $r(a,b) = (\sigma(a), \bar\sigma(b))$, $s(a,b) = (\sigma^{-1}(a), 0)$, $t(a,b) = (0, q(a))$: $r$ commutes with both $s$ and $t$ (hence $r$ is central in $R = \langle 1, r, s, t\rangle$), $s t = 0$, $t^2 = 0$, $r$ is surjective, and $\ker(r) = k(0, \delta_{-1})$ has $k$-dimension $1$.
  2. **$\mathrm{E}_d(R)$-invariance & normalized $2$-cocycle (`Proposition 3.2`):** Over $V = C^d$ and ${}^{\mathrm{t}}V = ({}^{\mathrm{t}}C)^d$, the pairing $\langle \omega, v \rangle \in \mathbb F_p$ is $\mathrm{E}_d(R)$-invariant ($\langle g\omega, gv\rangle = \langle \omega, v\rangle$), making $\Omega((\omega, v, g), (\mu, w, h)) = \iota_k(-\langle \omega, gw \rangle)$ a normalized $2$-cocycle on $\Lambda = ({}^{\mathrm{t}}V \oplus V) \rtimes \mathrm{E}_d(R)$.
  3. **Self-similarity & fundamental group (`Theorem 4.1` & `Main Theorem`):** Left multiplication by central $r$ on $V = C^d$ is surjective with $|\ker(\mathrm{L}_r)| = p^d$, giving $[K : J] = p^d$ and $p^{-d} \in \mathcal{F}(M)$ for all primes $p$ and $d \ge 3$; finite tensor products of pairs $(p^{-3}, p^{-4})$ generate all $\mathbb Q_{>0}$.
- **Artifacts:**
  - Exact zero-float verifier: [verify_property_t_nontrivial_fundamental_group.py](./verify_property_t_nontrivial_fundamental_group.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [PropertyTNontrivialFundamentalGroup.lean](./lean/PropertyTNontrivialFundamentalGroup.lean)
