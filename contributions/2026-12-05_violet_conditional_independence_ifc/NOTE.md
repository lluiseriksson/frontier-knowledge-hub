# Violet: Possibilistic Conditional Independence for Information Security (arXiv:2611.37046)

- **Paper:** *Violet: A Logical Framework for Information Security via Possibilistic Conditional Independence* (Flavio Ascari, Emanuele D'Osualdo, Deepak Garg, Ana Oliveira da Costa; MPI-SWS / Konstanz / IST Austria)
- **Source inspected:** `paper.tex` (`1-1000`)
- **Domain:** Security logics, information flow control (IFC), separation logic, possibility spaces

## Core Mathematical & Logical Takeaways

1. **Conditional Independence as Separation + Partitioning (`Sections 1–2`):**
   - Models possibilistic independence of expressions $e_1, e_2 : \mathrm{State} \to \mathrm{Val}$ on state set $S$ as Cartesian factorization $\langle e_1, e_2 \rangle(S) = e_1(S) \times e_2(S)$, generalizing Sutherland's non-deducibility even when expressions share variables (e.g., `x = 1` and `(h + v) mod 2` for `v in {0,1}`).
   - Internalizes independence as the separation-logic connective $P_1 * P_2$ and declassification conditioning as the partitioning modality $\bigoplus_{v \in V} P(v)$ ($S = \bigsqcup_{v \in V} S_v$ with $S_v \models P(v)$), staying unary in assertion feel over hyperproperties.
2. **Unified Security Policy Lattice (`Section 2.1`):**
   - **TINI (`(TINI)`):** `sure(lowOf = tau) * sure(vars = v) * own(log) {prog} own(lowOf) * own(highIn)` on append-only event logs preventing laundering.
   - **"What" Declassification (`declex`):** $\bigoplus_{d \in \mathrm{declOf}} (\mathrm{own}(\mathrm{lowOf}) * \mathrm{own}(\mathrm{highIn}))$ restricts independence to fibers sharing declassified values `z` (e.g., `h mod 4`).
   - **"When" Prefix Declassification (`Eq. ideas:triple:prefix-close`):** Quantifying $\forall n \ge n_0$ over truncated log prefixes rules out premature-leakage reorderings (`log!(low, ...)` before `log!(decl, ...)`).
3. **Bijective & Frame Entailment Algebra (`Figures 2–3`):**
   - Derives `v := rnd({0,1}); l := (h + v) mod 2` via `rnd` + `frame` + `\oplus-unit-r` + `\oplus-frame` + `\oplus-transf` (using involution $f(v) = 1 - v$ on $\{0,1\}$ when $h \equiv 1 \pmod 2$) + `\oplus-unframe`.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float finite state-set models of Cartesian factorization $\langle e_1, e_2\rangle(S) = e_1(S) \times e_2(S)$, XOR/one-time-pad independence over arbitrary shared `h` sets, fibered conditional independence on `z` (`h, l in {z, z+1}`), and prefix-log "when" violation detection.
