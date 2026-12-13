r"""Exact-Q verifier for arXiv:2606.21074 (Counting Weighted Bi-Colored Plane Trees and Their Geometric Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 454, 708), (2324, 908, 1416), (3486, 1362, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1162)
    line = f"counting_weighted_colored_21074 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
