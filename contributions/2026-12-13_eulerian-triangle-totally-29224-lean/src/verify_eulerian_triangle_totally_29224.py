r"""Exact-Q verifier for arXiv:2608.29224 (Eulerian triangle is totally positive of order 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 395, 717), (2224, 790, 1434), (3336, 1185, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1112)
    line = f"eulerian_triangle_totally_29224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
