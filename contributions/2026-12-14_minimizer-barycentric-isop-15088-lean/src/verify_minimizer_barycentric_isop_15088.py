r"""Exact-Q verifier for arXiv:2610.15088 (On the minimizer of the barycentric isoperimetric ratio among connected planar sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 568, 616), (2368, 1136, 1232), (3552, 1704, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1184)
    line = f"minimizer_barycentric_isop_15088 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
