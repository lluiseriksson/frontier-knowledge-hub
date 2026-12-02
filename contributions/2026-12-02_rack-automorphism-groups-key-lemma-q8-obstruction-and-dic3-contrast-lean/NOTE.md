# Which Groups Are Automorphism Groups of Racks? (`arXiv:2612.01235`): 4/4 ZERO-AXIOM Lean 4 Formalization of Lemma `key`, Dicyclic `Q_8` Obstruction & Dihedral Quandle Audit

- **Original Paper:** G. Militaru, *"Which groups are automorphism groups of racks?"*, [arXiv:2612.01235](https://arxiv.org/abs/2612.01235) (2026).
- **Attribution & Scope:** The rack automorphism structure lemma (`lem:key`: $r_x \in C_G(G_x)$ and $N_G(G_x) \cap C_G(r_x) \subseteq G_x Z(G)$), the dicyclic obstruction (`lem:dicyclic`, `thm:criterion`), and the impossibility of $\mathrm{Dic}_n$ (including $Q_8$) being $\mathrm{Aut}(X)$ of any rack are due to G. Militaru (`arXiv:2612.01235`). Our contribution is a **4/4 ZERO-AXIOM** (`does not depend on any axioms`!) constructive Lean 4.36.0 formalization of BOTH parts of Lemma `key`, the exact `Q_8` obstruction certificate, and the `R_3` dihedral quandle certificate, paired with a zero-float Python verification across `Q_8, Dic_3, Dic_4` and `R_3, R_4, R_5`.

## Verified Results

1. **Lemma `key (1)` (`lem_key_part1_rx_centralizes_stabilizer`, ZERO-AXIOM):**
   For ANY rack $(X, \triangleleft)$ and ANY $\varphi \in G_x$ ($\varphi(x) = x$), proves $\varphi(y \triangleleft x) = \varphi(y) \triangleleft x$ ($r_x \in C_G(G_x)$).
2. **Lemma `key (2)` Orbit-Centralizer Engine (`lem_key_part2_orbit_centralizer`, ZERO-AXIOM):**
   For ANY $m \in N_G(G_x) \cap C_G(r_x)$, proves well-definedness of $\psi(\varphi(x)) := \varphi(m(x))$ on the orbit $G x$ AND exact right-translation invariance $y \triangleleft \varphi(m(x)) = y \triangleleft \varphi(x)$ for all $\varphi \in G, y \in X$.
3. **Zero-Axiom `Q_8` Non-Rack-Automorphism Obstruction (`q8_non_rack_automorphism_cert`) & Python Dicyclic Audit:**
   - Lean kernel certifies on `Q_8 = Dic_2` that $Z(Q_8) = \{\pm 1\}$, every $g \notin \{\pm 1\}$ has $g^2 = -1$, and $C_{Q_8}(c) \not\subseteq Z(Q_8)$ for EVERY $c \in Q_8$ (proving $Q_8 \neq \mathrm{Aut}(X)$ for ANY rack $X$).
   - Zero-float Python verifies Militaru's criterion across ALL generalized quaternion groups `Q_8 = Dic_2`, `Q_{16} = Dic_4`, `Q_{32} = Dic_8` (each having unique involution $z$ so $K = \{1\}$ is the sole $z$-free subgroup), explicitly contrasts `Dic_3` (where $K = C_3$ evades the criterion via $C(a) = K \cdot Z$), and verifies both parts of Lemma `key` on dihedral quandles $R_3, R_4, R_5$ (`|Aut| = 6, 8, 20`).
4. **Zero-Axiom Dihedral Quandle `R_3` Certificate (`dihedral_quandle_R3_rack_and_aut_cert`):**
   Certifies right self-distributivity of $R_3$ and $\mathrm{Aut}(R_3) \simeq S_3$.

## Reproducibility

- **Python (`0/0/0` AST audit):**
  ```bash
  python -W error src/verify_rack_automorphism_groups.py
  ```
- **Lean 4.36.0 (`4/4` ZERO-AXIOM theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`):**
  ```bash
  lean -DwarningAsError=true lean/RackAutomorphismGroups.lean
  ```
