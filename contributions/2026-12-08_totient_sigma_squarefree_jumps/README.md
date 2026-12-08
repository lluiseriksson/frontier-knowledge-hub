# Simultaneous Jumps of $\varphi$ and $\sigma$ at Squarefree Integers (`arXiv:2612.11267`)

- **Paper:** *Simultaneous jumps of the totient and sum-of-divisors functions at squarefree integers* — Owen Blume, Jacob Mayle (`math.NT`).
- **Core results verified:**
  1. **Non-$8$-divisible jumps (`Theorem 1` & `Corollary 4`):** For positive $h$ with $8 \nmid h$, squarefree composite $(n, n+h)$ satisfy $\varphi(n+h) = \varphi(n)+h$ and $\sigma(n+h) = \sigma(n)+h$ iff $n=p(p+2a)$ and $n+h=(p+a-b)(p+a+b)$ with primes $p, p+a-b, p+a+b, p+2a$ ($a>b>0$), giving $h = a^2-b^2 \ge 12$. At $h=12$, this resolves the squarefree case of McCranie's conjecture ($n=p(p+8)$, minimal $(65, 77)$, $n \equiv 65 \pmod{72}$).
  2. **Three-prime factor solutions (`Theorem 2` & `Corollary 5`):** When both $n$ and $n+h$ are products of $3$ distinct primes, $n = p(p+d)(p+e)$ and $n+h = (p+b)(p+c)(p+f)$ with $0 < b < c < d < e < f$, $d+e = b+c+f$, $de = bc+bf+cf$, $h = bcf$, $32 \mid h$, $h \ge 320$, and Prouhet-Tarry-Escott degree-$2$ equivalence $\{p, p+d, p+e\} \stackrel{2}{=} \{p+b, p+c, p+f\}$. Minimal example: $(7337, 7657) = (11\cdot 23\cdot 29,\, 13\cdot 19\cdot 31)$ at $h=320$.
- **Artifacts:**
  - Exact zero-float verifier: [verify_totient_sigma_squarefree_jumps.py](./verify_totient_sigma_squarefree_jumps.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [TotientSigmaSquarefreeJumps.lean](./lean/TotientSigmaSquarefreeJumps.lean)
