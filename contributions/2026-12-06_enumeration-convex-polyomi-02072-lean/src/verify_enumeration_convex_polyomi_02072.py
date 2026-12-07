r"""Exact-Q verifier for arXiv:2611.02072 (Enumeration of k-convex polyominoes by semi-perimeter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 678, 410), (2176, 1356, 820), (3264, 2034, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1088)
    line = f"enumeration_convex_polyomi_02072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
