# Binomial K\"ahler Decompositions & Hochschild Homology of Additive Reciprocity Sheaves (arXiv:2611.26947)

- **Source:** Toshiro Hiranouchi and Rin Sugiyama, *Tensor products of additive groups as reciprocity sheaves*, [arXiv:2611.26947](https://arxiv.org/abs/2611.26947).
- **Domain:** Algebraic Geometry & Motivic Homotopy Theory / Modulus Sheaves

## Core Technical Mechanism
1. **Binomial Absolute K\"ahler Direct-Sum Formula (`thm:main`, `eq:maini`):** Over a perfect field $k$ of characteristic $p \neq 2$, for modulus pairs $\mathcal{G}_a = (\mathbf{P}^1, 2\infty)$ and $\mathcal{G}_m = (\mathbf{P}^1, (0)+(\infty))$, the Nisnevich reciprocity sheaf attached to the mixed tensor power $(\mathbb{G}_a^{\#})^{\otimes (n+1)} \otimes (\mathbb{G}_m^{\#})^{\otimes m}$ splits into absolute K\"ahler differential sheaves weighted strictly by binomial multiplicities:
   $$h_{0,\mathrm{Nis}}\!\left((\mathbb{G}_a^{\#})^{\otimes (n+1)} \otimes (\mathbb{G}_m^{\#})^{\otimes m}\right) \simeq \bigoplus_{q=0}^n (\Omega^{m+q})^{\oplus \binom{n}{q}}.$$
2. **Contrast with Pure Multiplicative Milnor $K$-Sheaves (`eq:Gmtensor`):** Pure multiplicative tensor powers $h_{0,\mathrm{Nis}}((\mathbb{G}_m^{\#})^{\otimes m})$ recover improved Milnor $K$-sheaves $\mathcal{K}_m^M \simeq \mathcal{H}^m(\mathbb{Z}(m))$, whereas introducing even a single additive cube-invariant factor $\mathbb{G}_a^{\#}$ breaks $\mathbf{A}^1$-invariance and triggers $2^n = \sum_{q=0}^n \binom{n}{q}$ absolute differential summands ($\Omega^m$ to $\Omega^{m+n}$, including low-degree $\mathbb{G}_a \oplus \Omega^1$ for $n=1$ and $\mathbb{G}_a \oplus (\Omega^1)^{\oplus 2} \oplus \Omega^2$ for $n=2$).
3. **Hochschild Homology Recovery of Top Degree (`thm:HHin`, `eq:HH-intro`):** Equipping $\mathbb{G}_a^{\#}$ with its associative affine-coordinate algebra structure inside $\mathbf{CI}$, the Hochschild complex $C_n^{(m)}(\mathbb{G}_a^{\#}) = (\mathbb{G}_a^{\#})^{\otimes (n+1)} \otimes (\mathbb{G}_m^{\#})^{\otimes m}$ isolates the top K\"ahler differential summand:
   $$h_{0,\mathrm{Nis}}\!\left(\mathrm{HH}_n^{(m)}(\mathbb{G}_a^{\#})\right) \simeq \Omega^{n+m}.$$
4. **Characteristic $\neq 2$ Determinant & Trace Pairing (`sec:prelim`, `app:diff`):** Divisibility by $2$ underpins the $F$-linear presentation of $\Omega_{F/\mathbb{Z}}^q$ and trace maps for finite field extensions $E/F$, matching the total Pascal branching rank $\sum_{q=0}^n (-1)^q \binom{n}{q} = 0$ ($n \ge 1$) of the Hochschild subcomplexes.

## Files
- `verify_additive_reciprocity_kahler_hochschild.py`: zero-float exact verification of binomial multiplicity tables, Pascal recursion $\binom{n+1}{q} = \binom{n}{q} + \binom{n}{q-1}$, total summand exponential count $2^n$, Euler alternating cancellation $\sum_{q=0}^n (-1)^q \binom{n}{q} = 0$, Hochschild complex top-degree isolation, and modulus divisor degree sums ($\deg(2\infty) = \deg((0)+(\infty)) = 2$).
- `AdditiveReciprocityKahlerHochschild.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
