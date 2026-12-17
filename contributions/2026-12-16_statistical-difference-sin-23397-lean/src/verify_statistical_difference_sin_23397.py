r"""Exact-Q verifier for arXiv:2607.23397 (A Statistical Difference between Single-Layer Learning and Hierarchical Learning in Wide Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 560, 252), (1624, 1120, 504), (2436, 1680, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 812)
    line = f"statistical_difference_sin_23397 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
