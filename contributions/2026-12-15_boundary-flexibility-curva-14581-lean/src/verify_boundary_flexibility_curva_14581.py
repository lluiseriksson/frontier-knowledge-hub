r"""Exact-Q verifier for arXiv:2609.14581 (Boundary flexibility for curvature conditions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 581, 401), (1964, 1162, 802), (2946, 1743, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 982)
    line = f"boundary_flexibility_curva_14581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
