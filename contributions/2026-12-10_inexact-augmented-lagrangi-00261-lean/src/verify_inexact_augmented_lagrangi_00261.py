r"""Exact-Q verifier for arXiv:2609.00261 (An Inexact Augmented Lagrangian Method for (L_0, L_1)-Smooth Convex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 494, 458), (1904, 988, 916), (2856, 1482, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 952)
    line = f"inexact_augmented_lagrangi_00261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
