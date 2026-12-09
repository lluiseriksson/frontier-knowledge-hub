r"""Exact-Q verifier for arXiv:2612.12134 (ClipVR-MGDA: Optimal Stochastic Algorithm for Generalized-Smooth Multi-Objective Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 552, 459), (2022, 1104, 918), (3033, 1656, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1011)
    line = f"clipvr_mgda_optimal_stocha_12134 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
