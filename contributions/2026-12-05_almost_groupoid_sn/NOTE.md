# Cycle #471 — arXiv:2611.40704 (`On almost groupoid associated to symmetric group S_n`)

**Author:** Mihai Ivan (West University of Timișoara)
**Source:** [arXiv:2611.40704](https://arxiv.org/abs/2611.40704) (`Mihai_Ivan-On_almost_groupoid_associated_to_symmetric_group_Sn.tex`)

## Key Findings & Independent Verification

1. **Exhaustive Axiom & Cayley-Table Audit of $G = M \times S_3$ (`order = 12`) and $H = M \times A_3$ (`order = 6`):**
   - Verified every cell of the paper's $12 \times 12$ partial multiplication table ($\odot$) and $6 \times 6$ normal almost subgroupoid table ($M \times A_3$) against explicit permutation composition $(\sigma_i \circ \sigma_j)(x) = \sigma_i(\sigma_j(x))$ (`72` defined composable entries and `72` empty non-composable entries in $M \times S_3$; `18` defined entries in $M \times A_3$ — 100% agreement under standard right-to-left composition).
   - Exhaustively checked axioms `(AG1)–(AG3)`, Proposition 2.1 `(i)–(viii)`, and Corollary 2.2 `(i)–(iii)` across all $12^3 = 1,728$ triples $(x, y, z) \in G^3$, isotropy groups $G(u_1), G(u_2)$, cyclic subgroupoids $\langle g_1 \rangle = \{u_1, g_1, g_2\}$ (`order 3`) and $\langle g_9 \rangle = \{u_2, g_9\}$ (`order 2`), and normality $g \odot h \odot g^{-1} \in M \times A_3$ across all `72` composable conjugations.
2. **Higher Symmetric Scaling ($M \times S_4$ and $M \times S_5$):**
   - Extended the Brandt almost-groupoid construction to $M \times S_4$ (`order = 48`): verified `(AG1)` associativity across all $48^3 = 110,592$ triples and confirmed normal almost subgroupoid chain $M \times V_4 \triangleleft M \times A_4 \triangleleft M \times S_4$ of orders `(8, 24, 48)`.
   - Constructed $M \times S_5$ (`order = 240`) and its normal almost subgroupoid $M \times A_5$ (`order = 120`), checking all `1,440` conjugations on a deterministic generator/representative basis plus all `(AG2)`/`(AG3)` laws across all `240` elements.
3. **Source LaTeX Errata Confirmed on Disk (`lines 222, 224, 296`):**
   - Documented 3 notation/cross-reference typos in `Mihai_Ivan-On_almost_groupoid_associated_to_symmetric_group_Sn.tex`:
     1. Line `222`: cites `Definition 3.1` where the definition is in Section 2 (`Definition 2.1`);
     2. Line `224`: writes `(a, \sigma_1 \circ \sigma_j \circ \sigma_k)` instead of `(a, \sigma_i \circ \sigma_j \circ \sigma_k)`;
     3. Line `296`: prints stray `\oslash` (`g_7 \oslash g_7`) instead of `\odot`.
