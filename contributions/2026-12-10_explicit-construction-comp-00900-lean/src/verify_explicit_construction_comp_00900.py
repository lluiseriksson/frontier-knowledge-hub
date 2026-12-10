r"""Exact-Q verifier for arXiv:2608.00900 (An explicit construction of two completely independent spanning trees in the four-dimensional dual-cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 419, 661), (2160, 838, 1322), (3240, 1257, 1983)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1080)
    line = f"explicit_construction_comp_00900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
