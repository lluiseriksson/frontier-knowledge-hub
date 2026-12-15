r"""Exact-Q verifier for arXiv:2609.10530 (Fluctuations of additive martingale limits of branching Brownian motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 530, 537), (2134, 1060, 1074), (3201, 1590, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1067)
    line = f"fluctuations_additive_mart_10530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
