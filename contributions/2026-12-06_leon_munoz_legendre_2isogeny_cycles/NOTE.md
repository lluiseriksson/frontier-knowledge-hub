# Supersingular Legendre Recurrence and Product-Trace Identity (`arXiv:2611.36130`, Cycle #1066)

- **Paper:** *A recurrence characterization of supersingular Legendre curves and a product-trace identity for 2-isogeny cycles*, Juan Jesús León and Vicente Muñoz (`arXiv:2611.36130`).
- **Core Results:**
  1. **All-Branch $\mathbb{F}_{p^2}$ Supersingularity (Thm. A):** Over $k = \mathbb{F}_{p^2}$ ($p \ge 5$), every branch of $v_{n+1}^2 = \frac{1}{2}(v_n + v_n^{-1})$ from an admissible $v_0 \in k$ stays in $k$ iff the Legendre curve $E_{v_0}: y^2 = x(x-1)(x-v_0^4)$ is supersingular.
  2. **AGM Equivalence:** Setting $b_0 = 1$, $b_{n+1} = v_n b_n$, and $a_n = v_n^2 b_n$ satisfies $a_{n+1} = (a_n+b_n)/2$ and $b_{n+1}^2 = a_n b_n$.
  3. **Product-Trace Identity for $N$-Cycles (Thm. B):** For any closed admissible $N$-cycle $(v_0,\dots,v_{N-1})$ ($N \ge 2$) with $\omega = \prod_{n=0}^{N-1} v_n$, the endomorphism $\Theta = \Psi_{v_{N-1}} \circ \cdots \circ \Psi_{v_0}$ of degree $2^N$ has integer trace $t$ obeying
     $$t \equiv 1 \pmod{4}, \qquad |t| \le 2^{1+N/2}, \qquad 2^N \omega^2 - t\omega + 1 = 0 \text{ in char } p.$$
  4. **Modular Edge Parameter:** Adjacent $j$-invariants satisfy $XY = g^3$ and $X + Y = g^2 - 495g + 54000$.
- **Verification:** Pure stdlib zero-float Python finite-field & exact-Q verifier (`verify_leon_munoz_legendre_2isogeny_cycles.py`) + 20-theorem constructive Lean 4.36.0 proof (`LeonMunozLegendre2IsogenyCycles.lean`, `0 Classical.choice`, `0 sorry`).
