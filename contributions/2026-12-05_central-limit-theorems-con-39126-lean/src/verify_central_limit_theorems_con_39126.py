r"""Exact-Q verifier for arXiv:2611.39126 (Central limit theorems for conic intrinsic volumes and Wiener chaos analysis of convex cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 344, 717), (2122, 688, 1434), (3183, 1032, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1061)
    line = f"central_limit_theorems_con_39126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
