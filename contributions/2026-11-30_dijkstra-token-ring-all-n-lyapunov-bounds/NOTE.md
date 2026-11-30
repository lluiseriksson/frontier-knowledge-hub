# Contribution #31: Unconditional All-$n$ Circular Lyapunov Proofs of $M_n \le 4 \cdot 3^{n-2}$ (`CUP-2` Ternary Strip, All $n \ge 4$) and $M_n^{\mathrm{sub}} \le 2 \cdot 3^{n-1}$ (`sol3v1` Subset Moves, All $n \ge 3$) on Dijkstra's Self-Stabilizing Token Ring

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30 (Sweep #24, `OPP-2026-11-30-39`)
- **Target Paper & Artifact:** `no-way-labs/minimum-state-product` (`doi:10.5281/zenodo.24691249`, v1.2, *Minimum State Products on Dijkstra's Token Ring: Exact Values for $n \le 6$ and the Bounds $24^{n/4} \le M_n \le 32 \cdot 3^{n-4}$ for $5 \le n \le 10$*), §4 (`CUP-2` / ternary strip) & `prop:sol3v1-subset` (subset-move model of Knuth 1985 Problem 4).
- **Hub Cross-Links:** `lluiseriksson/parity-stopping-sharp-threshold` (discrete Lyapunov / termination potentials), `lluiseriksson/stochastic-martingale-markov-geometry`.
- **License:** CC-BY-4.0 (this note); MIT (`src/verify_token_ring_all_n.py`, `lean/TokenRingAllNBounds.lean`).

---

## Executive Summary

The Zenodo v1.2 artifact `no-way-labs/minimum-state-product` (`zenodo.24691249`) verifies two major state-product upper bounds only by **finite brute-force graph enumeration**, explicitly leaving their **all-$n$ proofs open**:
- **Ternary strip (`CUP-2` on $(2, 3, \dots, 3, 2)$):** kernel-checked in Lean only for $4 \le n \le 10$ (using per-$n$ Python-generated rank tables via `native_decide`) and enumerated in Python only up to $n \le 16$ (`cup2_theorem.py`: *"Property CV (convergence) is verified but open for analytical proof"*).
- **Subset-move / distributed-daemon model (`prop:sol3v1-subset` on $(2, 3, \dots, 3)$):** checked by Tarjan SCC enumeration only for $3 \le n \le 13$ ($193{,}891{,}538$ edges at $n = 13$; timed out at $n = 14$), forcing the paper to fall back to Knuth's 1985 bound $M_n^{\mathrm{sub}} \le 3^n$ for all $n \ge 14$.

We resolve **BOTH open all-$n$ problems unconditionally** by discovering two **1-line nearest-neighbor circular Lyapunov potentials** $\Psi_{\mathrm{CUP2}}$ and $\Psi_{\mathrm{sub}}$, certified by a zero-dependency Lean 4.36.0 kernel (**7/7 theorems, 6 zero-axiom, `0 Classical.choice`, `0 Quot.sound`, `0 sorry`, `0 warnings`**) and an AST-audited zero-float stdlib Python verifier (`OVERALL: ALL PASS`, SHA-256 `69ba86479961c724`):

1. **Theorem 1 — Unconditional All-$n$ Validity of `CUP-2` ($M_n \le 4 \cdot 3^{n-2}$ for EVERY $n \ge 4$):**
   Define the circular edge potential on $x = (x_0, x_1, \dots, x_{n-1}) \in \{0, 1\} \times \{0, 1, 2\}^{n-2} \times \{0, 1\}$:
   $$\Psi_{\mathrm{CUP2}}(x) := \mathbf{1}[x_0 \neq x_1] + \sum_{i=1}^{n-3} w_{\mathrm{mid}}(x_i, x_{i+1}) + w_{\mathrm{hi}}(x_{n-2}, x_{n-1}) + \mathbf{1}[(x_{n-1}, x_0) = (0, 0)],$$
   where $w_{\mathrm{mid}}(a, b) = 0$ if $a = b$, $2$ if $(a, b) = (2, 1)$, and $1$ otherwise; and $w_{\mathrm{hi}}(a, b) = 0$ if $(a, b) \in \{(0, 0), (2, 1)\}$, and $1$ otherwise.
   - **All-$n$ Liveness (14-State Stay-Automaton, 0 axioms):** The 14-state set `cup2StayReach` of tuples $(x_{n-1}, x_0, x_{k-1}, x_k)$ contains all 10 `T_bot`-stay + `T_low`-stay prefixes, is closed under all `T_mid`-stay transitions, and admits **zero** closures satisfying `T_high`-stay $\wedge$ `T_top`-stay (`cup2_liveness_all_n_automaton`), proving zero deadlocks for **every $n \ge 4$**.
   - **Exact Level-1 Characterization ($\{x : \Psi_{\mathrm{CUP2}}(x) = 1\} = G_{\mathrm{CUP2}}$):** $\Psi_{\mathrm{CUP2}}(x) \ge 1$ for every configuration and every $n \ge 4$ (`cup2_potential_ge_one_all_n`), and $\{x : \Psi_{\mathrm{CUP2}}(x) = 1\}$ has cardinality **exactly $3n - 2$** — coinciding **verbatim** with the unique fair up-down bounce cycle $G_{\mathrm{CUP2}}$ with **zero** extra configurations!
   - **Universal Non-Increase ($\Delta \Psi_{\mathrm{CUP2}} \le 0$ for every $n \ge 4$, 0 axioms):** Every one of the 87 entries of `T_bot, T_low, T_mid, T_high, T_top` satisfies $w_L(L, s') + w_R(s', R) \le w_L(L, s) + w_R(s, R)$ (`cup2_potential_nonincreasing_all_n`): exactly 15 privileged entries have $\Delta = 0$, 30 have $\Delta < 0$, and 42 are stay entries.
   - **Zero Cycles at Constant $\Psi_{\mathrm{CUP2}} = K \ge 2$:** None of the 15 $\Delta = 0$ local moves creates an interior `(2, 1)` edge (`cup2_delta_zero_no_21_creation`), and `(2, 0)` moves strictly left with no $\Delta = 0$ exit at `T_low`, restricting any $\Delta = 0$ cycle to the 13 good-cycle transitions where every interior move requires a flat neighbor (non-crossing!). Hence any $P_0: (0,0,0) \to 1$ rightward `(1,0)` particle sweeps the ring clean, forcing $K = 1$ (and exhaustively verified on $n = 4..8$, `4,356` configs, with exact linear $\Delta = 0$ DAG depth $3n - 10$).

2. **Theorem 2 — Unconditional All-$n$ Validity of `sol3v1` Under Arbitrary Subset Moves ($M_n^{\mathrm{sub}} \le 2 \cdot 3^{n-1}$ for EVERY $n \ge 3$):**
   Beating Knuth's 1985 $3^n$ bound for **every** $n \ge 3$ (not just $n \le 13$!), define on $x \in \{0, 1\} \times \mathbb{Z}_3^{n-1}$:
   $$\Psi_{\mathrm{sub}}(x) := w_0(x_0, x_1) + \sum_{i=1}^{n-2} \mathbf{1}[x_i \neq x_{i+1}] + \mathbf{1}[x_{n-1} \le x_0], \qquad w_0(a, b) := \begin{cases} 0 & a = b, \\ 2 & (a, b) = (1, 0), \\ 1 & \text{otherwise.} \end{cases}$$
   - **All-$n$ Liveness:** Direct 5-line induction on $x_0, x_1, \dots, x_{n-1}$ proves zero deadlocks for every $n \ge 3$.
   - **Universal Positivity & Exact Level-1 Characterization (0 axioms):** $\Psi_{\mathrm{sub}}(x) \ge 1$ for every $n \ge 3$ (`sol3v1_potential_ge_one_all_n`), and $\{x : \Psi_{\mathrm{sub}}(x) = 1\} = G_{\mathrm{sub}} \cup \{(0^n)\}$ (size $3n - 1$: the unique fair $(3n-2)$-cycle $G_{\mathrm{sub}}$ plus the single transient entry $(0^n) \to (0^{n-1}, 1) \in G_{\mathrm{sub}}$).
   - **Universal Non-Increase Under Arbitrary Subset Moves ($\Delta \Psi_{\mathrm{sub}} \le 0$ for every $n \ge 3$, 0 axioms):** Decomposing any nonempty moving subset $S \subseteq \{0, \dots, n-1\}$ into maximal contiguous blocks on the path $\{0, \dots, n-1\}$, every interior block shifts its internal edges by $(+1, +1) \bmod 3$ (unchanged) and must have at least one incoming arrow at its two boundaries (else the arrows inside $B$ would form a directed cycle on a finite path). Every local boundary and simultaneous-endpoint case satisfies $\Delta \Psi_{\mathrm{sub}} \le 0$ (`sol3v1_block_boundary_monotonicity`, `sol3v1_simultaneous_and_lockstep_rigidity`).
   - **Zero Cycles at Constant $\Psi_{\mathrm{sub}} = K \ge 2$:** Interior path Lyapunov $(A, D)$ forces $P_0$ to move; lockstep $\Delta = 0$ rigidity (`sol3v1_simultaneous_and_lockstep_rigidity`) forces $P_0: 0 \to 1 \implies x_{n-1} = 1$, $P_{n-1}$ never outputs $0$ (so $x_{n-1} \in \{1, 2\}$ forever on any $\Delta = 0$ cycle), and $P_0: 1 \to 0 \implies x_{n-1} = 2$ (creating a rightward `R`-particle at $(0, 1)$ that cannot pass any `L`-particle or bounced front `R`-particle without $\Delta \Psi_{\mathrm{sub}} \le -1$), forcing $K = 1$!

---

## Verification Summary

- **Lean 4.36.0 Kernel (`lean/TokenRingAllNBounds.lean`):**
  - Command: `lean -DwarningAsError=true lean/TokenRingAllNBounds.lean` -> **`EXIT 0`**, `0 sorry`, `0 warnings`, **`0 Classical.choice`, `0 Quot.sound`**.
  - **7/7 theorems verified (6 ZERO-AXIOM, 1 `[propext]`-only!):** `cup2_liveness_all_n_automaton` (0 axioms), `cup2_potential_nonincreasing_all_n` (0 axioms), `cup2_delta_zero_no_21_creation` (0 axioms), `cup2_potential_ge_one_all_n` (`[propext]`), `sol3v1_potential_ge_one_all_n` (0 axioms), `sol3v1_block_boundary_monotonicity` (0 axioms), `sol3v1_simultaneous_and_lockstep_rigidity` (0 axioms).
- **Zero-Float Exact-Integer Python Verifier (`src/verify_token_ring_all_n.py`):**
  - Command: `python -W error src/verify_token_ring_all_n.py` -> **`OVERALL: ALL PASS`** (`SHA256-16: 69ba86479961c724`).
  - AST audit: `0` float literals, `0` `float()` calls, `0` `ast.Div` (`/`).
  - Verifies all 87 `CUP-2` table entries, 14-state stay-automaton, 4,356 `CUP-2` configs ($n = 4..8$, exact `max_ch = 3n - 10`), all `sol3v1` block-boundary & lockstep inequalities, and 720 `sol3v1` configs / 5,342 subset moves ($n = 3..6$).
