# Cycle #556 — Lower Bounds on Adam's Memory in Generalized Reachability Games with Target Sets of Size Two

- **arXiv:** [`2611.38855`](https://arxiv.org/abs/2611.38855) ([cs.GT] / [cs.LO])
- **Author:** Daniel Neider (TU Dortmund University / Research Center for Trustworthy AI, UA Ruhr)
- **Domain:** Graph Games / Generalized Reachability / Strategy Memory Lower Bounds
- **Slug:** `gen_reach_memory_lower_bounds`

## Paper Summary & Machine-Checked Verification

In generalized reachability games with $k$ target sets $F_1, \dots, F_k$ of size $|F_j| \le 2$, deciding the winner lies in $\mathrm{PSPACE}$ with exact complexity open; Fijalkow & Horn (2010/2013) and Bose et al. (2025/2026) asked whether **4 memory states** suffice for Adam (which would drop complexity to $\mathrm{coNP}^{\mathrm{NP}}$), while Fijalkow (2018) conjectured **2 states** suffice on acyclic arenas. Neider refutes **both** conjectures:

1. **Acyclic Refutation $\mathcal{G}_3$ (`Sec. 2`, `Thm. 2.2`, `k = 5`, $|V| = 18$, $\operatorname{mem}(\mathcal{G}_3) = 3 > 2$):**
   - Eve selects one of three color-pairs $\pi_1 = s\,a_1\,a_3\,x$ ($\{1,3\}$), $\pi_2 = s\,a_2\,a_3\,x$ ($\{2,3\}$), $\pi_3 = s\,a_2\,a_4\,x$ ($\{2,4\}$), then directs play to Adam's vertex $c_1$ (via $a_5$) or $c_2$ (via $b_4\,z\,b_5$).
   - The safe moves at $(c_1, c_2)$ are `(y, b_3)` after $\pi_1$, `(y, b_2)` after $\pi_2$, and `(b_4, b_2)` after $\pi_3$ — pairwise incompatible in at least one coordinate — forcing 3 memory states on an **acyclic** arena.
2. **Cyclic Refutations $\mathcal{G}_5$ (`Sec. 3`, `Thm. 3.2`, $\operatorname{mem} = 5 > 4$) & $\mathcal{G}_6$ (`Thm. 3.4`, $\operatorname{mem} = 6 > 4$):**
   - Both adapt Löding's framework by routing **some** options of Adam at $c$ back into **interior vertices** ($a_3$ in $\mathcal{G}_5$ option $\neg 4$; $a_3, a_5$ in $\mathcal{G}_6$ options $\neg 1, \neg 3$), instead of only last pre-$c$ vertices.
   - In both games, $k$ initial Eve paths $\pi_1, \dots, \pi_k$ miss single color $i$, while every option $\neg j$ ($j \neq i$) carries a color-$i$ threat continuation back to $c$, forcing pairwise distinct memory states $\mu^*(\pi_1), \dots, \mu^*(\pi_k)$.
   - Critically, memory updates $a_5 \to b_2$ (state 2 in $\mathcal{G}_5$) and $a_6 \to b_2$ (state 2 in $\mathcal{G}_6$) **never trigger** after reaching $c$, because post-$c$ entry to $a_5$ or $a_6$ occurs exclusively in states $\{4\}$ ($\mathcal{G}_5$) or $\{1,3,5\}$ ($\mathcal{G}_6$).
3. **Color-Padding Lemma (`Sec. 4`, `Lem. 4.1`) & Paper Audit Note:**
   - Prepending forced two-vertex path $a_{k+1} \to b_{k+1} \to s$ extends all three lower bounds to **every $k \ge 5$** (`acyclic mem >= 3`, `general mem >= 5`) and **every $k \ge 6$** (`general mem >= 6`), strictly separated from the general antichain upper bound $\binom{k}{\lfloor k/2 \rfloor}$ ($10$ at $k=5$, $20$ at $k=6$).
   - **Audit highlight (`intro.tex` l. 36):** Neider explicitly notes the proofs in the preprint are *pen-and-paper, not machine-checked*. Our cycle provides the **first complete Lean 4.36.0 zero-axiom + exhaustive Python machine verification** of $\mathcal{G}_3, \mathcal{G}_5, \mathcal{G}_6$ and the padding invariant.

## Verification Artifacts

- [`GenReachMemoryLowerBounds.lean`](GenReachMemoryLowerBounds.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) machine-checking $\mathcal{G}_3$ topological acyclicity, exhaustive win of Adam's 3-state Mealy automaton on all reachable paths, exhaustive impossibility of ALL 2-state reductions on $\mathcal{G}_3$, $\mathcal{G}_5$ (`10` paths + invariance + threat matrix + 4-state impossibility), $\mathcal{G}_6$ (`12` paths + invariance + threat matrix + 5-state impossibility), constructive list pigeonhole, and universal list-prefix padding.
- [`verify_gen_reach_memory_lower_bounds.py`](verify_gen_reach_memory_lower_bounds.py): Pure-stdlib exact verifier (`python3 -W error`, zero floats) independently graph-checking all vertices/edges/automata of $\mathcal{G}_3, \mathcal{G}_5, \mathcal{G}_6$, exhausting all 2-state strategy assignments on $\mathcal{G}_3$, confirming all threat paths for $\mathcal{G}_5, \mathcal{G}_6$, and checking padding consistency up to $k=12$.
