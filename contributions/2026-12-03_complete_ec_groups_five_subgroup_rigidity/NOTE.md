# Complete Existentially Closed Groups at Successor Cardinals: Five-Subgroup Rigidity (`arXiv:2612.00501`)

- **Paper:** Mattia Brescia (University of Naples Federico II), *Complete Existentially Closed Groups at Successor Cardinals*, `arXiv:2612.00501` (`math.GR` / `math.LO`).
- **Artifacts:**
  - Zero-float exact verifier: `src/verify_complete_ec_groups_five_subgroup_rigidity.py` (`OVERALL: ALL PASS`, `54 ms`, SHA-256 `f90bb84476c2f3e0e3c9a8a2057f419895be9603463b94320d3e3e6b802b1833`)
  - Deterministic certificate: `certificates/complete_ec_groups_five_subgroup_rigidity_cert.json`
  - Zero-dependency Lean 4.36.0 proof: `lean/CompleteEcGroupsFiveSubgroupRigidity.lean` (`20/20` theorems, `2.00 s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`13` completely axiom-free `[]`**)

## Key Verified Results & Universal Constructive Formalizations

1. **Universal Formalization of Brescia's Five-Subgroup Rigidity Breakthrough (`Lemma 4.6`, `T1–T8`, `T19–T20`, Check 2):**
   - **Step A (`D_4` no-cancellation & unique $D_1 \cdot D_2$ factorization, `T1–T4`):** Proved universally by structural induction on arbitrary freely reduced words in $D_4 = \langle x_\xi y_\xi \rangle$ that expanding into $P = D_1 * D_2 = F(x_\xi, y_\xi)$ has length $2k$, undergoes **zero cancellations** (`T3`), and lies in $(D_1 \setminus \{1\})(D_2 \setminus \{1\})$ **if and only if** the word is a single positive generator $x_i y_i$ (`T4`). Exhaustively cross-checked across all `936` reduced words of lengths `1..4` in rank `3` (`936/936` zero cancellations, `3/936` products).
   - **Step B (`D_5` commutator order-detection & permutation rigidity, `T5–T6`):** Proved universally that for $\alpha \ge \beta$ and $\xi < \eta$, the free-group projection $\pi_{\alpha,\beta} : P \twoheadrightarrow F(x_\alpha, y_\beta)$ kills $[x_\xi, y_\eta]$ while preserving $[x_\alpha, y_\beta]$ (length `4`), and that every strictly order-preserving bijection $\pi : \mathbb{N} \to \mathbb{N}$ is the identity (`T6`, verified exhaustively over all `24` permutations in $S_4$).
   - **Step C (`D_3` + $y_0$ conjugation rigidity, `T7–T8`, axiom-free `[]`):** Proved in an arbitrary group `H` that $f(y_0) = y_0$, $D_3 \cap y_0^{-1} D_3 y_0 = \{1\}$, and $f(h) h^{-1} \in D_3$ for all $h \in H$ force $f = \mathrm{id}_H$!
   - **NEW Five-Subgroup Necessity / Sharpness Audit (`T19–T20`):** Exhibited constructive nontrivial automorphisms preserving sub-families when dropping $D_5$ (index swap `0 ↔ 1`), dropping $D_4$ (`x_1 ↦ x_1⁻¹, y_0 ↦ y_0⁻¹` on rank `2`), or dropping $D_1, D_2$ (involution `x_i ↔ y_i⁻¹`).

2. **`Lemma 4.2` (`lem:pair-normal-form`) & `Lemma 4.3` (`lem:generic-escape`, `T9–T11`, Check 1):**
   - Exhaustively audited all `4,096` pairs $(u = p c^m q, v = r d^n s)$ in $\mathbb{Z}_4 * F(c, d)$ (`m, n ∈ {-2,-1,1,2}`): exact `16` matches satisfy $m = n = 1, qr = 1, sp = 1$, plus `48` sharpness counterexamples proving BOTH $uv \in A * \langle cd \rangle$ and $vu \in A * \langle dc \rangle$ are strictly required.
   - Axiom-free (`[]`) group-theoretic proofs of the forward normal-form identities (`T9`), innerness recovery $\varphi(h) = \varphi(hd)\varphi(d)^{-1} = q^{-1} h q$ (`T10`), and free-element generation $h = (hc)c^{-1}$ (`T11`).

3. **Transporter/Smallness Relations, 5-Tuple Uniqueness & Completeness Criterion (`Def. 2.3/2.4`, `Prop. 3.4`, `Prop. 4.7`, `Prop. 5.3`, `T12–T18`, Check 3):**
   - **All `7` structural theorems completely axiom-free (`[]`):** $B \le_{\mathrm{tr}} H \implies N_H(B) = B \land C_H(B) \le Z(B)$ (`T12`), transitivity of $\le_{\mathrm{sm}}$ (`T13`), 5-tuple automorphism uniqueness (`T14`), `Prop. 5.3` non-inner contradiction (`T15`), inner-automorphism coherence $g_\delta = g_\gamma$ (`T16`), trivial center of chain unions (`T17`), and centralizer-extension retraction (`T18`).
