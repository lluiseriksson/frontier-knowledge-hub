# Cycle #509 — Efficient Adversaries in Proof Complexity (`arXiv:2611.37552`)

- **Paper:** *Efficient Adversaries* (`arXiv:2611.37552`)
- **Authors:** Erfan Khaniki (University of Oxford), Ján Pich (University of Oxford), Dmitry Sokolov (Université de Montréal)
- **Target Theorems & Lower-Bound Methods Verified:**
  1. **Pudlák–Buss / Efficient Adversary Characterization (`prop:fadv`, `thm:efadv`):**
     - Honest $P$-adversary responses against an $r$-round prover with $s$-size queries compile via Modus Ponens into an $(r+2)$-height Frege refutation catching the adversary.
     - Conditional barrier (`thm:efadv`): hardness of the canonical pair of $\mathrm{EF}$ plus provably constructive anticheckers rules out randomized polynomial-size $\mathrm{EF}$-adversaries for $\neg \mathrm{lb}_A(\mathrm{SAT}, s)$ (and unconditionally without anticheckers for $\neg \mathrm{tt}(\mathrm{SAT}, s)$).
  2. **Krajíček Safe-Row Closure & GF(2) Extension on Lossless Expanders (`sec:width`, Lemmas `l:k1`–`l:k2`):**
     - Constructed explicit bipartite $(r, d+2)$-lossless expanders satisfying $|J_i(A^+)| \ge 4(d+2)$, executed the greedy closure loop $I_0 \mapsto \hat{I}$ (`|\hat{I}| \le 2|I|`) guaranteeing $|J_i \setminus \bigcup_{u \in \hat{I}} J_u| \ge |J_i| - 2(d+2)$ for all $i \notin \hat{I}$, verified non-empty unique boundary $|\partial_{A^+_{\hat{I}}}(K)| > 0$ for every nonempty $K$ with $|K| \le r$, and verified exact GF(2) linear extension (`l:k2`) from $\alpha$ on $I$ to $\alpha'$ on $I' \supseteq I$.
  3. **Monotonized Pseudowidth & Partial Multi-Matchings (`sec:pwd`, Lemma `l:pwlb`, `thm:epw`):**
     - Audited monotonization $C^{\sf mon}$ (replacing $\neg x_{i,j}$ by $\bigvee_{i' \ne i} x_{i',j}$), monotonicity under hole additions, mutual exclusion $x_{i,j} \wedge \bigvee_{i' \ne i} x_{i',j} = 0$ on partial matchings, hole-axiom weakening inclusion $C_0^{\sf mon} \subseteq C^{\sf mon}$, exact rational free-hole intersection bound $|H_{\mathrm{free}} \cap H_{\mathrm{sat}}| \ge \delta - 3wr \ge \delta/2$, and exact Bernoulli/union-bound inequality $|{\cal A}| L_{\pi} < (1 - \delta/4n)^{-r}$ via zero-float `Fraction` arithmetic.
  4. **Relative $k$-Evaluations for $\mathrm{AC}_d$-Frege (`thm:efadv-keval`):**
     - Audited parameter regimes $\delta < \epsilon < 1/9^d$ vs Ajtai/Krajíček $1/5^d$ restriction depth schedule.

## Source Typos Identified (`ead.tex`)
- Line 295: `restricitions` -> `restrictions`.
- Line 305: `additionaly` -> `additionally`.
- Line 415: `and leaving \phi is an axiom` -> `as an axiom`.
- Line 555: `D_{n,x_1,\dots,x_0}(a)` -> `D_{n,x_1,\dots,x_{t_0}}(a)`.
- Line 661: `(\nu-,\nu+]` -> `(\nu_-,\nu_+]`.

## Verification Artifacts
- Pure-stdlib exact lossless-expander, GF(2) safe-extension, monotonized pseudowidth & Pudlák–Buss game verifier: [verify_efficient_adversaries_pc.py](verify_efficient_adversaries_pc.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [EfficientAdversariesPC.lean](EfficientAdversariesPC.lean)
