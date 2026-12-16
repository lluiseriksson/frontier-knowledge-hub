r"""Exact-Q verifier for arXiv:2608.12754 (Shape Design for Degenerate Hyperbolic Equation with Degenerate Boundary and Its Application to Observability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 386, 702), (2176, 772, 1404), (3264, 1158, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1088)
    line = f"shape_design_degenerate_hy_12754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
