# arXiv:2611.27239 — The Power of Enumerations

- **Paper**: *The power of enumerations* (Karthik Ravishankar, University of Wisconsin–Madison, 2026).
- **Main Results**:
  1. **Genericity Separation (Theorem `thm:enumnosuf`)**: While enumerating a weak $1$- or $2$-generic characterizes computing it (and enumerating $2$-generics is sufficient to compute $2$-generics), this breaks down at $3$-genericity: **every $3$-generic set $G$ has an enumeration computing no weak $3$-generic**. Similarly, every weak $3$-generic has an infinite subset computing no weak $3$-generic (`Lemma 2.3`).
  2. **Randomness & Dimension 1 (`Lemma 3.1`, `Lemma 3.2`)**: Every weakly $2$-random has an enumeration computing no $1$-random, whereas every enumeration of a $1$-random computes a sequence of effective Hausdorff dimension $1$ via dyadic Chebyshev concentration ($P(|X-\mu| \ge 2^{2k/3}) \le 2^{-k/3}/4$).
  3. **Large $e$-Cones (`Theorem 1.2`, `Theorem 1.3`, `Theorem 4.3`)**: Resolves Slaman and Sorbi's question negatively—there exists a large enumeration cone (above a quasiminimal $e$-degree) containing **no minimal Turing degree** and no initial segment above $0$. Every comeager upward-closed class contains a large $e$-cone via **thick sets** ($01$/$10$ coding), and **no large $e$-cone is contained in the PA degrees** (via J. Miller's $\mathrm{DNC}_2$ multifunction lemma).

## 1. Key Combinatorial & Quantitative Mechanisms

1. **Locking Tree-Splitting Bound (`Lemma 2.3`, `Theorem 2.4`)**:
   - At stage $s+1 = \langle e, i \rangle$, extensions of length $k = i + s + 1$ over strings of length $i$ yield $2^{k-i} = 2^{s+1}$ candidates while forbidding at most $s$ strings $\rho_t$ ($t < s$). Since $2^{s+1} - s \ge 2$ for every $s \ge 0$, density of $U_e$ is unconditionally maintained.

2. **Thick-Set Enumeration Coding (`Definition 4.2`, `Theorem 4.3`)**:
   - A set $X \subseteq \omega$ is **thick** iff $(2n \in X \lor 2n+1 \in X)$ for every $n$. Encoding bit $0$ as $(0,1)$ and bit $1$ as $(1,0)$ at coordinates $(2g(\sigma), 2g(\sigma)+1)$ keeps $Y$ thick ($3^m$ valid thick prefixes vs. $2^m$ coded prefixes of length $2m$) while enabling every enumeration $f: \omega \to Y$ to decode an $X$-generic bit by bit.

3. **Chebyshev Dyadic Concentration (`Lemma 3.2`)**:
   - Over dyadic blocks of size $n = 2^{3m+1}$ with $\mu = 2^{3m}$ and $\sigma^2 = n/4 = 2^{3m-1}$, deviation threshold $t = 2^{2m}$ obeys $n / (4 t^2) = 2^{-(m+1)}$, giving summable tail error $\sum_{m=1}^M 2^{-(m+1)} < \tfrac{1}{2}$.
