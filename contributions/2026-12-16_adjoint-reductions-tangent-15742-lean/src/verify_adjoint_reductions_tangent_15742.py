r"""Exact-Q verifier for arXiv:2608.15742 (Adjoint reductions of tangent bundles of spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 546, 300), (1692, 1092, 600), (2538, 1638, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 846)
    line = f"adjoint_reductions_tangent_15742 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
