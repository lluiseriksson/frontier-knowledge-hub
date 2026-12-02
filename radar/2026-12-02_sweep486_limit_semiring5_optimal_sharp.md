# Sweep #486 — Optimal 3-Condition Recognition & First-Principles 15,751 Census of 5-Element Limit-Variety Semirings (`arXiv:2612.00756`)

- **Date:** 2026-12-02
- **Contribution:** `#469` (`contributions/2026-12-02_limit_semiring5_optimal_sharp`)
- **Opportunity / Lemma:** `OPP-2026-12-02-515` / `LEM-2026-12-02-14749`
- **Target:** Aifa Wang & Lili Wang (`arXiv:2612.00756`)
- **Headline Upgrades:**
  1. **Optimal 3-Condition Recognition & Theoretical Minimality:** Independently enumerated all `15` order-5 join-semilattices and all `15,751` five-element AIS from scratch (reproducing Theorem 3.1's `15,751->5,181->1,604->167->43->2` funnel and `+409,+29,+1,+14,+41` irredundancy), and crushed Theorem 3.1 from **5 conditions down to the exact theoretical optimum 3**: `~F1`, `~F2`, and the single 2-variable 4-word identity `x + xy = x^2 + xyx` (`15,751->5,181->1,604->2`, irredundancy `+299,+26,+1602`; reversed triple selects `{S^op, T^op}`). Proved `3` is unbeatable at order 5 via explicit order-5 subdirect squares `W1 <= f(T)^2` (`M_1\M_2`) and `W2 <= g(T)^2` (`M_2\M_1`).
  2. **Pentagon `N_5` Redundancy & Unique Near-Miss `A_7384`:** Among all `1,069` AIS on `N_5`, `H2` is `100%` redundant (`0` extra; all `14` extra live on 6 non-`N_5` semilattices). The unique near-miss `A_7384` (differing from `T` only at `2*3=3`) is killed by `x+xy=x^2+xyx` at the unique pair `(3,2)`.
  3. **Congruence Lattices & Free Algebras:** Full `B_5=52` partition check (`|Con(S)|=4, |Con(T)|=5, |Con(A_6203)|=5, |Con(A_7805)|=6`), 8-element quotient `Q <= U x B -> S`, and `|M_2(S)|=8, |F_2(S)|=21`.
  4. **`A_6203` Automaton Stabilization & `A_7805` Parity:** `A_6203` `(D,R,B)` triples already satisfy `W<=P` at `n=1` (`25` triples, `0/78,125` fails) and stabilize at `n=2` (`28` triples, `+3` new, `700` transitions, `0/87,500` fails); `A_7805` alternating cycles pass at `n=3,5` and fail at even `n=4` (`2/625` fails).
- **Verification:** Pure-stdlib zero-float verifier `ALL PASS` (SHA-256 `f6235443e391dae16208298d0ce83c6c41802f21002b35a166885f1e316270f5`) + `20/20` Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `9.01s`).
