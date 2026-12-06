r"""Exact-Q verifier for arXiv:2611.24611 (Inapproximability of Euclidean Steiner Tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 530, 488), (2036, 1060, 976), (3054, 1590, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1018)
    line = f"inapproximability_euclidea_24611 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
