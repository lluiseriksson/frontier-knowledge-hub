# 2612.11330 — A Proof of Haiman's Conjecture for Hook Shapes

- **Paper:** Keith McNulty, *A proof of Haiman's conjecture for hook shapes*, `arXiv:2612.11330`
- **Core Results Formalized & Verified:**
  1. **Iwahori–Hecke Algebra $H_n$ & Kazhdan–Lusztig Basis Positivity (`thm:main`, `thm:pervertex`)**: Exact polynomial construction of $H_n$ ($T_s^2 = (q-1)T_s + q$), Kazhdan–Lusztig elements $K_w = q^{\ell(w)/2} C'_w = \sum_{x \le w} P_{x,w}(q) T_x$ for $S_3, S_4$, hook monomial characters $\phi^{(a,1^{n-a})}_q(K_w) \in \mathbb{N}[q]$ symmetric and unimodal about $q^{\ell(w)/2}$, per-vertex functionals $\Phi^{(a)}_i(K_u) \in \mathbb{N}[q]$ summing to $\kappa_a \phi^{(a,1^{n-a})}_q$, and exact `exa:n3` / `exa:n4` tables ($3214, 3412, 4231, 4321$).
  2. **Symmetric-Function Chain & Murnaghan–Nakayama Inequalities (`cor:chain`, `cor:MN`, `rem:unimodal`)**: Exact Kostka/Schur expansion $(k-1)s_{(k,1^b)} - (b+1)s_{(k-1,1^{b+1})} = \sum_{j=0}^{k-2} h_j m_{(k-j,1^b)}$, Newton's identity $n e_n = \sum_{k=1}^n (-1)^{k-1} p_k e_{n-k}$, and the $a=2$ monotone-path evaluation $\phi^{(2,1^{n-2})}_q(K_w)$.
  3. **Smooth Permutations & Acyclic Orientation Formula (`thm:orientintro`, `lem:smoothblocks`)**: Verification of $\Phi^{(a)}_i(q^{\ell(w)/2} C'_w) = \sum_{O} \binom{s(O)-1}{n-a} q^{\operatorname{asc}(O)}$ over acyclic orientations with unique sink $i$ for $3412,4231$-avoiding permutations.
- **Verification (`ovh-compute`):**
  - `python3 -W error verify_haiman_hook_hecke_characters.py` -> exact $\mathbb{Z}[q]$ Hecke multiplication, KL characters, symmetric unimodality, Kostka identity, and acyclic orientation counts (`OVERALL: ALL PASS`).
  - `lean lean/HaimanHookHeckeCharacters.lean` -> 20 `Init`-only Lean 4.36.0 theorems, `-DwarningAsError=true`, `AXIOMS_VERIFIED=ALL_ZERO_BAD`.
