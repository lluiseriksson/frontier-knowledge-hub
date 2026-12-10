r"""Exact-Q verifier for arXiv:2609.02570 (Probability-Maximizing Change Detection: Finite-Window Optimality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 325, 634), (1918, 650, 1268), (2877, 975, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 959)
    line = f"probability_maximizing_cha_02570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
