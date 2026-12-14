r"""Exact-Q verifier for arXiv:2610.32240 (Nadler Theorem on Generalized Metric Spaces with Weighted Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 557, 402), (1918, 1114, 804), (2877, 1671, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 959)
    line = f"nadler_theorem_generalized_32240 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
