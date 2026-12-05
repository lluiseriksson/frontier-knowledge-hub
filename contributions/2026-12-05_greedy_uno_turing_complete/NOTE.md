# Cycle #533: Turing Completeness of Greedy UNO & VASS Decidability (`arXiv:2611.29739`)

- **Paper:** T. V. Kuptsov & G. A. Khaziev (MSU / IITP RAS / Central Univ.), *Turing Completeness of Greedy UNO with an Ultimately Periodic Infinite Deck* ([arXiv:2611.29739](https://arxiv.org/abs/2611.29739), `cs.CC`)
- **Source Audited:** `papers/2611_29739/main.tex` (`833` lines, full read)

## Key Mathematical Contributions
1. **`Theorem \ref{thm:main}` & `Corollaries \ref{cor:complete}–\ref{cor:forced}`:** Compiles arbitrary `N`-instruction two-counter Minsky machines `\mathcal{M}` into an ultimately periodic UNO draw pile `u w_{\mathcal{M}}^\omega` using a fixed `17`-card prefix `u` and quadratic period `|w_{\mathcal{M}}| \le N(25 + 7N)`. Under the greedy policy (and forced-play rules without tie-breaking), the compatible card type is unique at every reachable play, terminating iff `\mathcal{M}` halts (`\Sigma^0_1`-complete).
2. **Segment Compiler & J-Counter Jump Addressing:** Encodes instruction counter via `p \equiv i + j \pmod N` using `J^2 = \bb{r1}^{2j}` tokens stripped two-at-a-time by `\TEST`, conditional branch `\FLAG`, `\PRE(x)`, `\CORE_X`, and two `\Pi`-drain gadgets, preserving `U_A = \bb{y2}^a` and `U_B = \bb{y3}^b`.
3. **Busy Beaver Duration & Unrestricted Play Contrast (`Prop \ref{prop:bb}`, `Prop \ref{prop:passive-halt}`, `Thm \ref{thm:vass}`):** Proves finite greedy play duration `\UU(n)` outgrows every total computable function, exhibits an unrestricted voluntary-draw trace winning from a passive `\HALT` segment, and reduces voluntary-draw existential termination (`\textsc{Uno-Exists-Finite}`) to fixed-dimension `2|\Gamma| = 96`-counter VASS reachability (`\mathcal{F}_{100}`, primitive recursive via Leroux–Schmitz).

## Full TeX Source Audit (`main.tex`, `833` lines)
- Checked every microstep trace in `Lemmas 5.2–5.4` (`\TEST`, `\PRE`, `\GIVE`, `\FLAG`, `\Pi`, `\CORE_X`, drains, and `\HALT` passive/active branches), `Appendix C`, and `Proposition 7.2`:
  - All card multiplicities, color/symbol compatibility rules, Skip/Draw-Two mechanics, and draw-pile card counts (`\TEST = 8`, `\GIVE = 4`, `\FLAG = 3`, `\CORE_X = 6`) match cleanly with no off-by-one defects.
  - Size formulas (`App \ref{app:size}`, `lines 768–776`): `22 + 2o + 3\lceil(o+1)/2\rceil` (`\INC`), `27 + 2z + 3\lceil(z+1)/2\rceil` (`\DEC`), `17` (`\HALT`), and uniform upper bound `25 + 7N` hold verbatim; `Appendix D` example (`INC(A, 1); HALT`) gives `25 + 17 = 42`.
  - Fixed-dimension VASS argument (`Thm \ref{thm:vass}`, `lines 566–627`) faithfully avoids zero-tests on nonterminal turns via `(h-1)+1` positive guards and discharges winning empty-hand constraints at terminal control self-loops.

## Verification Artifacts
- `verify_greedy_uno_turing_complete.py`: Pure-stdlib zero-float UNO VM & Minsky-to-UNO compiler (`python -W error`) compiling and executing end-to-end UNO games under exact rules (`Section \ref{sec:model}`): checks `App D` `INC; HALT`, a 5-instruction addition loop (`3 + 2 = 5`), a multiplication-by-2 loop (`2 * 3 = 6`) triggering `z`-wraparound passive skips, the `Prop 7.2` unrestricted passive-HALT escape trace, and all `|S_i| <= 25 + 7N` & unique-play-type invariants.
- `GreedyUnoTuringComplete.lean`: `20` constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`).
