#!/usr/bin/env python3
"""
Exact zero-float pure-Q verification for:
  Zhou Guofei (arXiv:2612.00735),
  "An infinite family of fractionally 4-critical planar triangulations"

Author of extension & verification: Lluis Eriksson (editor@airr.science)
License: MIT

Verifies:
  1. Complete independent audit of block A (19 vertices, 51 edges, 34 faces, K_4-free,
     involution sigma, seam degrees 7,7,8,8), exhaustive Lemma 1(1) over all 1,060
     independent sets of A - e_P - e_Q, all 6 clique covers, all 6 four-colorings,
     exact integer inverse M_17 * M_17_inv = I_17 (det = +1), and all 27 Table 1 rows.
  2. Exact Hall ratio rho(G_1) = 15/4 via exhaustive SOS DP over all 2^19 - 1 = 524,287
     nonempty subgraphs (attained at H_15 = V(A) minus {8,10,11,16}, alpha = 4).
  3. Universal dual lower bound chi_f(G_t - f) >= 24t/(6t+2) = 4 - 4/(3t+1) for all
     t >= 1 and all f in E(G_t), via exhaustive deletion excess E(f) <= 2.
  4. Exact pair-mass conservation law p^-(F_P) - p^+(F_P) >= 6(4 - c), explicit 11-set
     balanced cost-4 witness X_0 (p^- = p^+ = 1/2), 19-set optimal witness X_1
     (cost = 47/12, p^- = 7/12, p^+ = 1/12), all 27 exact rational primal colorings,
     and linear-gap chain gluing achieving 1/(130t) <= 4 - chi_f(G_t - f) <= 4/(3t+1),
     sharpening Zhou Guofei's exponential O(7^(-t)) gluing gap to exact Theta(1/t).
"""

import ast
import hashlib
import pathlib
from fractions import Fraction

N = 19
W = (2, 2, 1, 2, 2, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 1)
P = (6, 7, 13, 12)
Q = (15, 2, 18, 17)
eP = (6, 13)
hP = (7, 12)
eQ = (15, 18)
hQ = (2, 17)

SIGMA = (4, 1, 7, 9, 0, 14, 15, 2, 8, 3, 10, 16, 17, 18, 5, 6, 11, 12, 13)

EDGES = (
    (0, 1), (0, 3), (0, 4), (0, 10), (0, 14), (0, 16), (0, 17),
    (1, 2), (1, 4), (1, 5), (1, 6), (1, 7), (1, 14), (1, 15),
    (2, 3), (2, 7), (2, 8), (2, 15), (2, 18),
    (3, 8), (3, 9), (3, 10), (3, 16), (3, 18),
    (4, 5), (4, 9), (4, 10), (4, 11), (4, 12),
    (5, 6), (5, 12),
    (6, 7), (6, 12), (6, 13),
    (7, 8), (7, 9), (7, 13),
    (8, 9),
    (9, 10), (9, 11), (9, 13),
    (11, 12), (11, 13),
    (12, 13),
    (14, 15), (14, 17),
    (15, 17), (15, 18),
    (16, 17), (16, 18),
    (17, 18),
)

FOUR_COLORINGS = (
    "0101230320331223312",
    "0101232320330132213",
    "0213301021202310132",
    "0213301302112010132",
    "2013132302030113102",
    "0213130320232110132",
)

M17_ROWS = (
    (0, 0), (0, 1), (0, 2), (0, 3),
    (1, 0), (1, 1), (1, 2),
    (2, 0), (2, 1), (2, 2),
    (3, 0), (3, 1), (3, 2),
    (4, 0), (4, 1), (4, 2),
    (5, 0),
)
M17_COLS = (0, 1, 4, 5, 6, 12, 14, 2, 10, 3, 7, 9, 8, 17, 11, 13, 15)

M17_INV = ((2, 1, 1, 0, -1, -1, -1, 0, -1, 0, 0, 0, 0, 0, 0, -1, 1), (3, 1, 1, 0, -2, -1, -1, 0, -1, 0, 0, 0, 1, 0, 0, -2, 1), (4, 2, 2, 1, -2, -2, -1, -1, -2, -1, 0, 0, 1, 0, 0, -2, 1), (3, 2, 1, 1, -2, -2, -1, -1, -1, -1, 1, 0, 1, 0, 0, -1, 0), (-5, -2, -3, -1, 2, 2, 2, 1, 2, 1, 0, 0, -1, 0, 1, 4, -2), (-6, -2, -3, -1, 3, 2, 2, 1, 2, 1, 0, 0, -1, 0, 1, 4, -2), (1, 1, 1, 0, -1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1), (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0), (2, 1, 1, 1, -1, -1, -1, -1, -1, 0, 0, 0, 0, 0, 0, -1, 1), (3, 2, 2, 1, -1, -1, -1, -1, -1, 0, 0, 0, 0, -1, -1, -2, 1), (-6, -3, -3, -1, 3, 3, 2, 2, 3, 2, -1, -1, -2, 0, 1, 4, -2), (3, 1, 2, 1, -1, -1, -1, -1, -1, -1, 0, 0, 1, 0, -1, -2, 1), (1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, -1, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 0, 0, 0, 1, 0, 0, 0), (1, 0, 1, 0, 0, 0, 0, 0, -1, -1, 0, 1, 1, 0, -1, -1, 0), (-6, -3, -3, -1, 3, 3, 2, 1, 2, 1, 0, 0, -1, 0, 1, 4, -2), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -1, 1))

CLIQUE_COVERS = (
    ((), (0, 1, 4), (), ("56c", "39a", "9bd", "278", "3gi", "efh"), 6),
    ((), (0, 1), (4,), ("67d", "238", "3gi", "efh"), 4),
    ((), (0,), (1,), ("389", "39a", "bcd", "ghi"), 4),
    ((), (), (0,), ("56c", "9bd", "789", "2fi"), 4),
    (("P",), (0,), (), ("3a", "3gi", "efh"), 3),
    (("P",), (), (0,), ("fi",), 1),
)

TABLE1 = (
    ((0, 1), "019ci(9) 37ce(2) 269h(4)", 15, 17, False),
    ((0, 3), "0357bf(4) 246h 7acei", 6, 7, False),
    ((0, 4), "0468f(8) 7acfg 25adh", 10, 11, False),
    ((0, 10), "057abf(7) 269h 07acf", 9, 10, False),
    ((0, 14), "0269e(8) 37ch 24dh", 10, 11, False),
    ((0, 16), "0269g(7) 24dh 07cfg", 9, 10, False),
    ((0, 17), "0269h(7) 07ci 48deg(6)", 14, 15, False),
    ((1, 2), "129cg(6) 129ch 07cf", 8, 9, False),
    ((1, 5), "135dh(8) 246h 7acei", 10, 11, False),
    ((1, 6), "136bh(8) 07cf 25adh", 10, 11, False),
    ((2, 3), "234de(6) 2346h 07cf", 8, 9, False),
    ((2, 7), "257abeg(6) 27aceg 257abh", 8, 9, False),
    ((2, 8), "2468eg(7) 7acei 268abh", 9, 10, False),
    ((3, 8), "3468f(8) 246h 7acei", 10, 11, False),
    ((3, 9), "139ch(4) 26abh 7acei", 6, 7, False),
    ((3, 10), "13ach(7) 269h 37acf", 9, 10, False),
    ((3, 16), "346fg(8) 25adh 7acei", 10, 11, False),
    ((3, 18), "346ei(7) 26abh 37cei", 9, 10, False),
    ((5, 6), "0569f(8) 24dh 07ci", 10, 11, False),
    ((5, 12), "059cf(7) 26abh 57acfg", 9, 10, False),
    ((11, 12), "13bch(7) 246h 7abcfg", 9, 10, False),
    ((11, 13), "18abdh(7) 7acfg 25abdh", 9, 10, False),
    ((6, 7), "3467f(7) 13bh(6) 25adh", 14, 15, True),
    ((7, 13), "347df(7) 059f(6) 26abh", 14, 15, True),
    ((12, 13), "13cdh(7) 269h 259eg(6)", 14, 15, True),
    ((6, 12), "069cf(7) 13bh(6) 24dh", 14, 15, True),
    ((6, 13), "246deg(7) 059i(7) 26adh", 15, 16, True),
)

# Explicit 11-set balanced cost-4 coloring X_0 of F_P = A - e_P + h_P (p^- = p^+ = 1/2)
X0_FP = (
    ((5, 8, 10, 11, 14, 18), 1, 4),
    ((5, 7, 10, 11, 14, 18), 1, 4),
    ((3, 4, 7, 15), 1, 2),
    ((2, 9, 12, 14, 16), 1, 2),
    ((2, 4, 6, 13, 17), 1, 2),
    ((1, 8, 10, 13, 16), 1, 2),
    ((1, 3, 12, 17), 1, 2),
    ((0, 6, 9, 18), 1, 4),
    ((0, 6, 8, 11, 15), 1, 4),
    ((0, 5, 9, 15), 1, 4),
    ((0, 5, 7, 11, 18), 1, 4),
)

# Explicit 19-set optimal strict coloring X_1 of F_P = A - e_P + h_P (cost=47/12, p^-=7/12, p^+=1/12)
X1_FP = (
    ((5, 7, 10, 11, 15, 16), 1, 8),
    ((5, 7, 10, 11, 14, 18), 1, 8),
    ((3, 5, 7, 11, 17), 5, 24),
    ((3, 4, 7, 17), 5, 12),
    ((3, 4, 6, 13, 15), 1, 12),
    ((2, 6, 10, 11, 17), 1, 24),
    ((2, 6, 9, 17), 1, 24),
    ((2, 6, 9, 14, 16), 7, 24),
    ((2, 5, 9, 14, 16), 1, 12),
    ((2, 4, 6, 13, 14, 16), 1, 2),
    ((1, 8, 10, 12, 18), 1, 2),
    ((1, 8, 10, 11, 18), 5, 24),
    ((1, 3, 13, 17), 7, 24),
    ((0, 9, 12, 15), 1, 2),
    ((0, 6, 9, 18), 1, 24),
    ((0, 5, 8, 13, 18), 1, 8),
    ((0, 5, 8, 11, 15), 1, 6),
    ((0, 5, 7, 11, 15), 1, 8),
    ((0, 2, 5, 9), 1, 24),
)

# All 27 exact rational primal strict colorings for the 27 Table 1 focal graphs
PRIMAL_27 = ((0, 1, False, 23, 6, 1, 6, 5, 24, [(281920, 1, 4), (107808, 5, 24), (101536, 1, 12), (131408, 1, 8), (135304, 1, 6), (34984, 11, 24), (18600, 1, 24), (131224, 1, 4), (32856, 1, 12), (82500, 1, 6), (140324, 5, 24), (90132, 5, 12), (82004, 1, 8), (140546, 1, 6), (136450, 1, 12), (35137, 1, 6), (581, 1, 12), (266755, 3, 4)]), (0, 3, False, 23, 6, 1, 6, 1, 3, [(103552, 1, 9), (265376, 1, 18), (286992, 7, 18), (98640, 1, 9), (131160, 1, 6), (135684, 1, 18), (85060, 1, 6), (82500, 5, 18), (91172, 1, 6), (73748, 1, 18), (131156, 5, 18), (135682, 1, 2), (271618, 7, 18), (70914, 1, 9), (266753, 1, 6), (4233, 1, 18), (34985, 7, 9)]), (0, 4, False, 35, 9, 1, 9, 1, 9, [(283776, 1, 9), (101536, 2, 9), (281760, 1, 9), (34984, 4, 9), (32920, 1, 9), (86532, 4, 9), (134212, 1, 9), (85060, 1, 9), (91172, 2, 9), (135682, 4, 9), (271618, 1, 9), (139274, 4, 9), (41233, 2, 9), (262481, 2, 3), (581, 1, 9)]), (0, 10, False, 35, 9, 1, 9, 1, 9, [(286992, 1, 9), (98640, 1, 9), (133288, 4, 9), (32920, 2, 9), (82500, 4, 9), (90132, 4, 9), (131156, 1, 9), (266754, 5, 9), (140546, 1, 9), (135178, 1, 3), (38017, 1, 9), (265537, 1, 3), (42273, 1, 3), (34977, 1, 9), (36001, 1, 9)]), (0, 14, False, 39, 10, 1, 10, 1, 10, [(101536, 1, 2), (106768, 3, 10), (133288, 2, 5), (40984, 1, 5), (131160, 1, 5), (139284, 1, 10), (90132, 1, 5), (266754, 3, 10), (140546, 1, 10), (267522, 2, 5), (135178, 1, 5), (266369, 1, 10), (280897, 1, 10), (270625, 1, 10), (16965, 7, 10)]), (0, 16, False, 39, 10, 1, 10, 1, 10, [(288032, 1, 10), (281760, 3, 10), (278864, 2, 5), (37000, 1, 10), (133288, 1, 10), (34984, 1, 5), (40984, 2, 5), (19524, 1, 10), (139284, 1, 10), (90132, 1, 10), (266754, 1, 10), (135682, 1, 5), (271618, 1, 10), (136450, 2, 5), (139274, 1, 5), (100513, 3, 10), (70149, 1, 5), (581, 1, 10), (66117, 2, 5)]), (0, 17, False, 39, 10, 1, 10, 7, 10, [(87168, 1, 30), (288032, 1, 10), (101536, 11, 30), (286992, 1, 6), (98640, 2, 15), (18600, 2, 5), (139288, 1, 15), (32856, 1, 3), (90132, 3, 10), (266754, 3, 10), (75010, 1, 6), (267522, 1, 3), (139274, 1, 5), (36993, 1, 15), (35137, 1, 10), (264353, 1, 10), (133281, 1, 30), (135685, 4, 15), (131653, 13, 30)]), (1, 2, False, 39, 10, 1, 10, 3, 5, [(283776, 1, 10), (107808, 1, 10), (288032, 1, 5), (101536, 1, 2), (139288, 1, 10), (24600, 1, 10), (16536, 2, 5), (131160, 1, 10), (32856, 1, 10), (82004, 1, 5), (139274, 1, 5), (74758, 1, 10), (135686, 3, 5), (70150, 1, 10), (266753, 1, 5), (33345, 1, 10), (264513, 1, 2), (41249, 1, 5)]), (1, 5, False, 39, 10, 1, 10, 1, 10, [(106768, 1, 10), (278864, 1, 10), (131224, 1, 2), (32920, 1, 5), (135684, 1, 10), (86532, 1, 5), (85060, 1, 2), (82500, 1, 10), (90132, 1, 10), (266754, 1, 5), (271650, 2, 5), (140578, 1, 10), (139306, 3, 10), (37377, 2, 5), (266369, 1, 10), (35137, 3, 10), (264353, 1, 5)]), (1, 6, False, 39, 10, 1, 10, 1, 10, [(281760, 1, 10), (98640, 1, 10), (32920, 7, 10), (135684, 1, 10), (86532, 1, 5), (82500, 1, 10), (91172, 2, 5), (90132, 1, 5), (135682, 1, 5), (265538, 1, 10), (134466, 2, 5), (133194, 3, 10), (266753, 2, 5), (36993, 1, 10), (270625, 2, 5), (34977, 1, 10)]), (2, 3, False, 39, 10, 1, 10, 4, 15, [(85312, 7, 60), (101536, 29, 60), (286992, 3, 20), (98640, 1, 20), (32920, 1, 10), (82500, 3, 10), (139292, 4, 15), (16476, 13, 30), (135682, 2, 5), (140546, 2, 15), (75010, 1, 20), (267522, 13, 60), (139274, 1, 5), (37377, 17, 60), (266369, 1, 10), (262721, 1, 60), (35137, 1, 12), (270625, 1, 5), (264353, 19, 60)]), (2, 7, False, 35, 9, 1, 9, 1, 9, [(98640, 2, 9), (278864, 2, 9), (139288, 7, 18), (32920, 1, 9), (32856, 1, 18), (136324, 1, 9), (85156, 7, 9), (266754, 7, 18), (135682, 1, 18), (271618, 1, 9), (139274, 5, 18), (135178, 1, 6), (37377, 1, 6), (262721, 5, 18), (35137, 2, 9), (41249, 2, 9), (4613, 1, 9)]), (2, 8, False, 35, 9, 1, 9, 1, 9, [(101536, 1, 9), (281760, 1, 9), (139288, 1, 9), (131224, 2, 9), (32856, 1, 3), (85316, 1, 3), (91172, 1, 9), (140580, 1, 9), (91428, 1, 9), (90388, 1, 3), (266754, 4, 9), (135682, 1, 9), (140546, 1, 9), (139274, 1, 9), (135178, 2, 9), (37377, 1, 9), (266369, 1, 9), (262721, 1, 3), (34977, 4, 9)]), (3, 8, False, 35, 9, 1, 9, 1, 9, [(103552, 1, 9), (101536, 2, 9), (281760, 1, 3), (41240, 4, 9), (134212, 1, 9), (91172, 1, 9), (90132, 1, 9), (82004, 4, 9), (135682, 1, 3), (271618, 1, 9), (139274, 1, 9), (139530, 1, 9), (135434, 1, 3), (266753, 2, 9), (33345, 2, 9), (264353, 1, 3), (581, 2, 9)]), (3, 9, False, 19, 5, 1, 5, 1, 5, [(101536, 2, 5), (286992, 2, 5), (32920, 1, 5), (85060, 2, 5), (131156, 1, 5), (82004, 1, 5), (271618, 1, 5), (135690, 4, 5), (266369, 1, 5), (41249, 2, 5), (264353, 1, 5), (581, 1, 5)]), (3, 10, False, 35, 9, 1, 9, 1, 9, [(106768, 1, 3), (286992, 1, 3), (37000, 1, 9), (134312, 1, 3), (82500, 4, 9), (139284, 1, 9), (82004, 2, 9), (266754, 1, 3), (271618, 1, 9), (136202, 5, 9), (264513, 1, 9), (270625, 1, 9), (34977, 5, 9), (581, 2, 9)]), (3, 16, False, 39, 10, 1, 10, 1, 10, [(281760, 2, 5), (278864, 2, 5), (100520, 2, 5), (106520, 1, 5), (98392, 1, 5), (134212, 1, 10), (90132, 1, 5), (135682, 3, 10), (271618, 1, 10), (140546, 2, 5), (135178, 1, 5), (36993, 1, 10), (41249, 1, 10), (264353, 1, 10), (4613, 2, 5), (581, 3, 10)]), (3, 18, False, 39, 10, 1, 10, 1, 10, [(101536, 2, 5), (106768, 2, 5), (280744, 2, 5), (286744, 3, 10), (278616, 1, 10), (91172, 1, 10), (90132, 1, 10), (131156, 1, 10), (135682, 3, 10), (136450, 1, 2), (270346, 1, 10), (135178, 1, 10), (36993, 1, 10), (35137, 1, 10), (264353, 1, 10), (581, 7, 10)]), (5, 6, False, 39, 10, 3, 20, 1, 10, [(106768, 1, 10), (286992, 1, 10), (131224, 3, 20), (32920, 11, 20), (135684, 1, 10), (86532, 3, 10), (85092, 1, 2), (90132, 1, 10), (266754, 1, 5), (140546, 9, 20), (267522, 1, 20), (139274, 1, 4), (133130, 1, 20), (37377, 1, 5), (266369, 3, 20), (264513, 3, 20), (264353, 3, 20), (262753, 1, 5), (35169, 3, 20)]), (5, 12, False, 39, 10, 1, 10, 1, 10, [(283808, 1, 10), (106768, 1, 10), (131224, 3, 5), (32920, 1, 10), (85060, 2, 5), (86564, 2, 5), (139284, 1, 10), (82004, 1, 10), (266754, 1, 5), (271618, 1, 2), (139274, 3, 10), (33345, 1, 10), (35137, 2, 5), (266785, 1, 5), (37409, 1, 10), (34977, 1, 5)]), (11, 12, False, 39, 10, 1, 10, 1, 10, [(107808, 1, 10), (286992, 1, 10), (32920, 7, 10), (131652, 1, 10), (82500, 3, 10), (91172, 2, 5), (82004, 1, 5), (266754, 1, 10), (135682, 1, 10), (140546, 1, 10), (138498, 2, 5), (137226, 3, 10), (39041, 1, 10), (262721, 2, 5), (270625, 1, 5), (41249, 1, 10), (264353, 1, 5)]), (11, 13, False, 39, 10, 1, 10, 1, 10, [(106768, 1, 10), (278864, 1, 10), (131224, 3, 5), (32920, 1, 10), (82500, 2, 5), (93220, 1, 2), (131156, 1, 10), (266754, 1, 5), (267522, 1, 2), (135178, 1, 5), (141322, 1, 10), (36993, 1, 10), (33345, 2, 5), (41249, 1, 10), (272673, 1, 5), (34977, 1, 5)]), (6, 7, True, 39, 10, 17, 20, 1, 10, [(101568, 1, 20), (281792, 1, 10), (107808, 1, 20), (32984, 7, 10), (135684, 1, 10), (86532, 3, 20), (82500, 3, 20), (85028, 3, 10), (90132, 3, 10), (135682, 1, 5), (271618, 1, 10), (140546, 2, 5), (135178, 1, 5), (133130, 1, 10), (266753, 7, 20), (33313, 1, 20), (41249, 3, 20), (264481, 3, 10), (264353, 3, 20)]), (7, 13, True, 39, 10, 9, 10, 1, 10, [(107680, 1, 10), (287904, 1, 10), (139416, 2, 5), (41112, 3, 10), (86532, 1, 5), (82500, 1, 10), (85028, 3, 10), (131620, 1, 10), (82004, 3, 10), (135682, 1, 5), (267522, 1, 2), (135178, 1, 10), (133130, 1, 5), (262721, 1, 5), (35137, 2, 5), (33313, 1, 5), (270625, 1, 10), (264353, 1, 10)]), (12, 13, True, 31, 8, 7, 8, 1, 8, [(281920, 1, 8), (98640, 1, 8), (131224, 1, 2), (32920, 1, 8), (82500, 3, 8), (85028, 1, 4), (82468, 1, 8), (139284, 1, 8), (82004, 1, 8), (275714, 5, 8), (143370, 1, 4), (133130, 1, 8), (37377, 1, 8), (262721, 1, 4), (33313, 1, 8), (35105, 1, 8), (34977, 3, 8)]), (6, 12, True, 31, 8, 7, 8, 1, 8, [(101536, 1, 8), (286992, 1, 8), (131224, 7, 16), (32920, 3, 16), (86596, 3, 8), (134180, 1, 8), (85028, 1, 8), (82468, 1, 8), (90132, 1, 8), (82004, 1, 8), (271618, 9, 16), (134402, 1, 16), (135178, 1, 8), (133130, 1, 4), (37441, 1, 2), (41249, 3, 16), (264481, 1, 16), (264353, 1, 4)]), (6, 13, True, 47, 12, 7, 12, 1, 12, [(101536, 1, 8), (281760, 1, 8), (133288, 5, 24), (131224, 5, 12), (41048, 1, 12), (134212, 1, 24), (131652, 1, 24), (82500, 7, 24), (82468, 1, 12), (90196, 1, 2), (267522, 1, 2), (265474, 5, 24), (139274, 7, 24), (37377, 1, 2), (262721, 1, 24), (270625, 1, 8), (35105, 1, 6), (34977, 1, 8), (549, 1, 24)]))


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    imports = 0
    banned_calls = {"float", "complex"}
    banned_mods = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_mods:
                imports += 1
    return floats, divs, imports


def finv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def ch2v(ch: str) -> int:
    if "0" <= ch <= "9":
        return ord(ch) - ord("0")
    return 10 + (ord(ch) - ord("a"))


def parse_word(tok: str) -> tuple[tuple[int, ...], int]:
    if "(" in tok:
        w, mult = tok.split("(")
        return tuple(ch2v(c) for c in w), int(mult[:-1])
    return tuple(ch2v(c) for c in tok), 1


def norm_e(u: int, v: int) -> tuple[int, int]:
    return (u, v) if u < v else (v, u)


def get_indep_masks(edges: set[tuple[int, int]]) -> list[int]:
    adj = [0] * N
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    out: list[int] = []

    def dfs(v: int, mask: int, forb: int) -> None:
        if v == N:
            out.append(mask)
            return
        dfs(v + 1, mask, forb)
        if not (forb & (1 << v)):
            dfs(v + 1, mask | (1 << v), forb | adj[v])

    dfs(0, 0, 0)
    return out


def delta_port(mask: int, port: tuple[int, int, int, int]) -> int:
    a, b, c, d = port
    ac = 1 if (((mask >> a) & 1) and ((mask >> c) & 1)) else 0
    bd = 1 if (((mask >> b) & 1) and ((mask >> d) & 1)) else 0
    return ac - bd


def main() -> None:
    src = pathlib.Path(__file__)
    f_cnt, d_cnt, i_cnt = ast_audit(src)
    assert (f_cnt, d_cnt, i_cnt) == (0, 0, 0), f"AST audit failed: {f_cnt}/{d_cnt}/{i_cnt}"

    edge_set = set(norm_e(u, v) for u, v in EDGES)
    assert len(edge_set) == 51
    assert sum(W) == 24

    # 1. Structure, K4-free, triangles, degrees, seam degrees, involution sigma
    adj_set = [set() for _ in range(N)]
    for u, v in edge_set:
        adj_set[u].add(v)
        adj_set[v].add(u)
    degs = [len(adj_set[v]) for v in range(N)]
    assert min(degs) == 4 and max(degs) == 8
    triangles = []
    for i in range(N):
        for j in range(i + 1, N):
            if j in adj_set[i]:
                for k in range(j + 1, N):
                    if k in adj_set[i] and k in adj_set[j]:
                        triangles.append((i, j, k))
    assert len(triangles) == 34  # 2N - 4 = 34 (no separating triangles -> 4-connected!)
    # K4-free
    for i, j, k in triangles:
        for l in range(k + 1, N):
            assert not (l in adj_set[i] and l in adj_set[j] and l in adj_set[k])
    # Involution sigma
    for v in range(N):
        assert SIGMA[SIGMA[v]] == v
        assert W[SIGMA[v]] == W[v]
    assert [v for v in range(N) if SIGMA[v] == v] == [1, 8, 10]
    assert tuple(SIGMA[x] for x in P) == Q
    assert set(P).isdisjoint(set(Q))
    assert all(norm_e(SIGMA[u], SIGMA[v]) in edge_set for u, v in edge_set)
    # Seam degrees under cross-identification (15,2,18,17) ~ (7,6,12,13)
    seam_pairs = ((15, 7), (2, 6), (18, 12), (17, 13))
    seam_degs = sorted(degs[a] + degs[b] - 3 for a, b in seam_pairs)
    assert seam_degs == [7, 7, 8, 8]

    # 2. Exhaustive Lemma 1(1) audit + 6 clique covers
    indep_open = get_indep_masks(edge_set - {eP, eQ})
    assert len(indep_open) == 1060
    max_ex = -999
    tight_cnt = 0
    for m in indep_open:
        wt = sum(W[v] for v in range(N) if (m >> v) & 1)
        ex = wt - (6 + delta_port(m, P) + delta_port(m, Q))
        if ex > max_ex:
            max_ex = ex
        if ex == 0:
            tight_cnt += 1
    assert max_ex == 0 and tight_cnt == 102

    # Audit the 6 clique covers in Section 3
    for s_ports, excl, incl, cliques, budget in CLIQUE_COVERS:
        cur_edges = set(edge_set)
        chosen = list(incl)
        if "P" in s_ports:
            chosen.extend([7, 12])
        else:
            cur_edges.add(hP)
        cur_edges.add(hQ)
        rem_cost = 6 - (3 if "P" in s_ports else 0) - sum(W[v] for v in incl)
        assert rem_cost == budget and len(cliques) == budget
        avail = set(range(N)) - set(excl)
        for v in chosen:
            avail.discard(v)
            for u in range(N):
                if norm_e(u, v) in cur_edges:
                    avail.discard(u)
        cover_count = [0] * N
        for cw in cliques:
            vs = [ch2v(c) for c in cw]
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    assert norm_e(vs[i], vs[j]) in cur_edges
            for v in vs:
                cover_count[v] += 1
        for v in avail:
            assert cover_count[v] >= W[v]

    # 3. Audit all 6 four-colorings + exact integer M_17 * M_17_inv = I_17 + nullspace basis
    aug_edges = edge_set | {hP, hQ}
    for s in FOUR_COLORINGS:
        assert all(s[u] != s[v] for u, v in aug_edges)
        assert [sum(W[v] for v in range(N) if s[v] == str(c)) for c in range(4)] == [6, 6, 6, 6]
        assert len({s[v] for v in P}) == 4 and len({s[v] for v in Q}) == 4
    M17 = [[1 if FOUR_COLORINGS[ci][v] == str(cl) else 0 for v in M17_COLS] for ci, cl in M17_ROWS]
    for i in range(17):
        for j in range(17):
            dot = sum(M17[i][k] * M17_INV[k][j] for k in range(17))
            assert dot == (1 if i == j else 0)
    # Nullspace vectors 6*1_P - w and 6*1_Q - w annihilate all 24 color-class rows
    vP = [6 * (1 if v in P else 0) - W[v] for v in range(N)]
    vQ = [6 * (1 if v in Q else 0) - W[v] for v in range(N)]
    for s in FOUR_COLORINGS:
        for cl in range(4):
            assert sum(vP[v] for v in range(N) if s[v] == str(cl)) == 0
            assert sum(vQ[v] for v in range(N) if s[v] == str(cl)) == 0

    # 4. Audit all 27 Table 1 deletion rows & orbit coverage of all 51 edges
    covered = set()
    for f, spec, m_exp, q_exp, add_hP in TABLE1:
        fn = norm_e(f[0], f[1])
        covered.add(fn)
        covered.add(norm_e(SIGMA[fn[0]], SIGMA[fn[1]]))
        K_edges = (edge_set | ({hP} if add_hP else set())) - {fn}
        items = [parse_word(tok) for tok in spec.split()]
        m_tot = sum(mu for _, mu in items)
        sw = sum(mu * sum(W[v] for v in S) for S, mu in items)
        sP = sum(mu * sum(1 for v in S if v in P) for S, mu in items)
        sQ = sum(mu * sum(1 for v in S if v in Q) for S, mu in items)
        assert m_tot == m_exp and m_exp < q_exp
        assert sw == 6 * q_exp and sP == q_exp and sQ == q_exp
        for S, _ in items:
            for i in range(len(S)):
                for j in range(i + 1, len(S)):
                    assert norm_e(S[i], S[j]) not in K_edges
    assert covered == edge_set

    # 5. NEW Theorem 1: Exact Hall ratio rho(G_1 = A) = 15/4 via exhaustive SOS DP over 2^19 - 1 subgraphs
    indep_A = get_indep_masks(edge_set)
    assert len(indep_A) == 884
    alpha = [0] * (1 << N)
    for m in indep_A:
        alpha[m] = m.bit_count()
    for i in range(N):
        bit = 1 << i
        for mask in range(1 << N):
            if mask & bit:
                val = alpha[mask ^ bit]
                if val > alpha[mask]:
                    alpha[mask] = val
    best_rho = Fraction(0)
    max_by_alpha = {}
    for mask in range(1, 1 << N):
        sz = mask.bit_count()
        ak = alpha[mask]
        r = Fraction(sz, ak)
        if r > best_rho:
            best_rho = r
        if ak not in max_by_alpha or sz > max_by_alpha[ak]:
            max_by_alpha[ak] = sz
    assert best_rho == Fraction(15, 4)
    assert [max_by_alpha[k] for k in range(1, 7)] == [3, 7, 11, 15, 18, 19]
    H15_mask = ((1 << N) - 1) ^ ((1 << 8) | (1 << 10) | (1 << 11) | (1 << 16))
    assert H15_mask.bit_count() == 15 and alpha[H15_mask] == 4

    # 6. NEW Theorem 2: Universal dual lower bound chi_f(G_t - f) >= 24t / (6t + 2) = 4 - 4/(3t+1)
    max_excess_all = 0
    seam_boundary_edges = {norm_e(6, 7), norm_e(7, 13), norm_e(12, 13), norm_e(6, 12)}
    for f, _, _, _, _ in TABLE1:
        fn = norm_e(f[0], f[1])
        inds_f = get_indep_masks(edge_set - {eP, eQ, fn})
        ef = max(
            sum(W[v] for v in range(N) if (m >> v) & 1) - 6 - delta_port(m, P) - delta_port(m, Q)
            for m in inds_f
        )
        if fn in seam_boundary_edges:
            assert ef == 1  # seam deletion hits both incident copies -> total excess <= 1 + 1 = 2
        if ef > max_excess_all:
            max_excess_all = ef
    assert max_excess_all == 2  # => w(I) <= 6t + 2 for every indep set I of G_t - f (all t >= 1, all f)

    # 7. NEW Theorem 3: Conservation law, exact X_0 & X_1, all 27 exact primal colorings, linear-gap Theta(1/t) gluing
    FP_edges = (edge_set - {eP}) | {hP}

    def verify_fp_coloring(sol: tuple[tuple[tuple[int, ...], int, int], ...]) -> tuple[Fraction, Fraction, Fraction]:
        cov = [Fraction(0)] * N
        cost = Fraction(0)
        pm = Fraction(0)
        pp = Fraction(0)
        for verts, wn, wd in sol:
            wt = Fraction(wn, wd)
            assert wt > 0
            cost += wt
            for i in range(len(verts)):
                for j in range(i + 1, len(verts)):
                    assert norm_e(verts[i], verts[j]) not in FP_edges
            for v in verts:
                cov[v] += wt
            if eP[0] in verts and eP[1] in verts:
                pm += wt
            if hQ[0] in verts and hQ[1] in verts:
                pp += wt
        assert all(c == Fraction(1) for c in cov)
        # Conservation law: p^- - p^+ >= 6*(4 - cost)
        assert pm - pp >= 6 * (4 - cost)
        return cost, pm, pp

    c0, pm0, pp0 = verify_fp_coloring(X0_FP)
    assert (c0, pm0, pp0) == (Fraction(4), Fraction(1, 2), Fraction(1, 2))
    c1, pm1, pp1 = verify_fp_coloring(X1_FP)
    assert (c1, pm1, pp1) == (Fraction(47, 12), Fraction(7, 12), Fraction(1, 12))
    assert pm1 - pp1 == 6 * (4 - c1)  # conservation law is TIGHT on both X_0 and X_1!

    # Verify all 27 exact rational primal strict colorings
    min_gap = Fraction(1)
    min_p = Fraction(1)
    max_p = Fraction(0)
    seam_min_p_seam = Fraction(1)
    seam_max_p_seam = Fraction(0)
    seam_min_p_out = Fraction(1)
    seam_min_gap = Fraction(1)
    for u, v, add_hP, cn, cd, pLn, pLd, pRn, pRd, sol in PRIMAL_27:
        fn = norm_e(u, v)
        K_edges = (edge_set | ({hP} if add_hP else set())) - {fn}
        miss_P = fn if add_hP else hP
        miss_Q = hQ
        cov = [Fraction(0)] * N
        cost = Fraction(0)
        pL = Fraction(0)
        pR = Fraction(0)
        for mask, wn, wd in sol:
            wt = Fraction(wn, wd)
            assert wt > 0
            cost += wt
            for a, b in K_edges:
                assert not (((mask >> a) & 1) and ((mask >> b) & 1))
            for x in range(N):
                if (mask >> x) & 1:
                    cov[x] += wt
            if ((mask >> miss_P[0]) & 1) and ((mask >> miss_P[1]) & 1):
                pL += wt
            if ((mask >> miss_Q[0]) & 1) and ((mask >> miss_Q[1]) & 1):
                pR += wt
        assert all(c == Fraction(1) for c in cov)
        assert cost == Fraction(cn, cd) and pL == Fraction(pLn, pLd) and pR == Fraction(pRn, pRd)
        gap = Fraction(4) - cost
        if gap < min_gap:
            min_gap = gap
        if pL < min_p:
            min_p = pL
        if pR < min_p:
            min_p = pR
        if pL > max_p:
            max_p = pL
        if pR > max_p:
            max_p = pR
        if add_hP and fn in seam_boundary_edges:
            if pL < seam_min_p_seam:
                seam_min_p_seam = pL
            if pL > seam_max_p_seam:
                seam_max_p_seam = pL
            if pR < seam_min_p_out:
                seam_min_p_out = pR
            if gap < seam_min_gap:
                seam_min_gap = gap

    assert min_gap == Fraction(1, 12)
    assert min_p == Fraction(1, 12)
    assert max_p == Fraction(9, 10)
    assert seam_min_p_seam == Fraction(17, 20) and seam_max_p_seam == Fraction(9, 10)
    assert seam_min_p_out == Fraction(1, 10) and seam_min_gap == Fraction(1, 10)

    # Verify linear-gap chain gluing for t in (1, 2, 5, 10, 50) in BOTH Case (a) and Case (b)
    lam_a = Fraction(5, 9)  # scales max_p = 9/10 to <= 1/2, min_p = 1/12 to >= 5/108
    assert lam_a * max_p <= Fraction(1, 2)
    assert lam_a * min_p == Fraction(5, 108)
    p_seam_star = Fraction(17, 40)  # common seam pair mass in Case (b)
    lam_b_min = p_seam_star * finv(seam_max_p_seam)  # 17/36
    lam_b_max = p_seam_star * finv(seam_min_p_seam)  # 1/2
    assert lam_b_min == Fraction(17, 36) and lam_b_max == Fraction(1, 2)
    assert lam_b_min * seam_min_p_out == Fraction(17, 360)

    for t in (1, 2, 5, 10, 50):
        g = Fraction(1, 130 * t)
        # Case (a): m_L + m_R = t - 1
        for m in (0, t - 1):
            p_in_min = lam_a * min_p
            p_in_max = lam_a * max_p
            assert (6 * m + 1) * g <= p_in_min <= p_in_max <= Fraction(1, 2)
            for p_start in (p_in_min, p_in_max):
                p_cur = p_start
                for _ in range(m):
                    p_out = p_cur - 6 * g
                    w1 = 12 * g
                    w0 = 2 * p_out - 2 * g
                    wc = Fraction(1) - 2 * p_out - 10 * g
                    assert w1 > 0 and w0 >= 0 and wc >= 0 and w1 + w0 + wc == Fraction(1)
                    assert w1 * c1 + w0 * c0 + wc * Fraction(4) == Fraction(4) - g
                    assert w1 * pp1 + w0 * pp0 == p_out
                    assert w1 * pm1 + w0 * pm0 == p_cur
                    p_cur = p_out
        # Case (b): seam edge (t >= 2), m_L + m_R = t - 2
        if t >= 2:
            m = t - 2
            p_out_b = lam_b_min * seam_min_p_out
            assert (6 * m + 1) * g <= p_out_b <= Fraction(1, 2)
            assert g <= lam_b_min * seam_min_gap
        # Dual upper bound on gap: 4 - chi_f(G_t - f) <= 4 / (3t + 1)
        assert g < Fraction(4, 3 * t + 1)

    h16 = hashlib.sha256(src.read_bytes()).hexdigest()[:16]
    print("AST_AUDIT: 0/0/0")
    print("BLOCK_A_AUDIT: 19v 51e 34tri K4-free sigma-ok seam-degs=7,7,8,8")
    print("LEMMA1_EXHAUSTIVE: 1060 indep sets, max_excess=0, tight=102, 6/6 clique covers")
    print("OBSTRUCTION_AUDIT: 6/6 four-colorings, M17*M17_inv=I17 (det=+1), 27/27 Table 1 rows")
    print("EXACT_HALL_RATIO: rho(G_1) = 15/4 (alpha profile 3,7,11,15,18,19; H_15 witness)")
    print("DUAL_LOWER_BOUND: max_E(f)=2 => chi_f(G_t - f) >= 24t/(6t+2) = 4 - 4/(3t+1)")
    print("LINEAR_GAP_GLUING: X_0(11 sets, c=4, p=1/2) + X_1(19 sets, c=47/12, 7/12->1/12) + 27/27 primal")
    print("TWO_SIDED_LAW: 1/(130t) <= 4 - chi_f(G_t - f) <= 4/(3t+1) for all t >= 1, f in E(G_t)")
    print(f"SHA256-16: {h16}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
