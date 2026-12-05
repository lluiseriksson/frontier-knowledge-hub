# Cycle #510 — Modal Negations & Paranormality in Minimal Modal Logic $\mathbf{E}$ (`arXiv:2611.36329`)

- **Paper:** *From Non-normality to Paranormality: Modal Negations in the Logic $\mathbf{E}$* (`arXiv:2611.36329`)
- **Author:** Esha Jain (IIIT-Delhi)
- **Target Semantics, Countermodels & Theorems Verified:**
  1. **Classical Neighbourhood Equivalence & Decent Negations (`lem:decent neg`):**
     - Verified $\Diamond \neg \alpha \equiv \neg_B \alpha$ ($\neg\Box\alpha$) and $\Box \neg \alpha \equiv \neg_D \alpha$ ($\neg\Diamond\alpha$) across all $2^3$-subset truth assignments and all finite neighbourhood frames.
     - Verified on the 1-world frame $W=\{w\}$, $N(w)=\{\{w\}\}$ that both $\neg_B$ and $\neg_D$ coincide with classical negation, establishing $n$-verificatio and $n$-falsificatio parity alternation for $n=0,\dots,20$.
  2. **Failure of ECQ, LEM, Global Contraposition & All Four De Morgan Laws (`thm:ecq fails`, `thm:lem fails`, `thm:contra rule failure in E`, `thm:demorgan failure in E`):**
     - Independently evaluated every explicit finite neighbourhood countermodel ($\mm$ on $\{w,s,t\}$ and $\mm_1,\dots,\mm_4$), plus ran an exhaustive brute-force sweep over all $256$ two-world neighbourhood frames confirming countermodels even at $|W|=2$.
  3. **LFIs and LFUs in $\mathbf{E}$ (`sec:lfi and lfu`, `lem:lfi nb nd condition`, `lem:lfu nb nd condition`):**
     - Verified soundness of $\circ_B\alpha := \alpha\to\Box\alpha$, $\circ_D\alpha := \alpha\to\Diamond\alpha$ (LFI explosion restoration & non-triviality witnesses) and $\db\alpha := \Box\alpha\to\alpha$, $\dD\alpha := \Diamond\alpha\to\alpha$ (LFU LEM restoration & non-triviality witnesses).
  4. **Monotonic ($\mathbf{EM}$) & Regular ($\mathbf{EMC}$) Extensions (`sec:comparison`):**
     - Enumerated monotonic 2-world frames and verified that $\mathbf{EM}$ restores global contraposition plus $(\sim\alpha \lor \sim\beta) \to \sim(\alpha \land \beta)$ and $\sim(\alpha \lor \beta) \to (\sim\alpha \land \sim\beta)$ for both $\neg_B,\neg_D$, while $\mathbf{EMC}$ adds $\neg_B(\alpha\land\beta)\leftrightarrow(\neg_B\alpha\lor\neg_B\beta)$ and $\neg_D(\alpha\lor\beta)\leftrightarrow(\neg_D\alpha\land\neg_D\beta)$ while leaving the opposite De Morgan direction invalid.

## Source Typos Identified (`fntp.tex`)
- Line 65: `sequitor` -> `sequitur`.
- Lines 93, 95: mismatch between header symbol `\mathscr{L}` and prose symbol `\sr`.
- Line 501: `w\not\in V(q)` missing subscript (`V_1(q)`).
- Lines 562–563: stray line break between `\mathcal` and `{U}`.

## Verification Artifacts
- Pure-stdlib finite neighbourhood-semantics & countermodel verifier: [verify_paranormal_modal_logic_e.py](verify_paranormal_modal_logic_e.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [ParanormalModalLogicE.lean](ParanormalModalLogicE.lean)
