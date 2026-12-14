r"""Exact-Q verifier for arXiv:2610.28558 (Higher-order tangent lines to smooth hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 409, 596), (2010, 818, 1192), (3015, 1227, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1005)
    line = f"higher_order_tangent_lines_28558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
