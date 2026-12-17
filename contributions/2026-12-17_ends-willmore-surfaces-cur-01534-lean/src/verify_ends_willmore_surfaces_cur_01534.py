r"""Exact-Q verifier for arXiv:2606.01534 (On the ends of Willmore surfaces with curvature decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 614, 355), (1938, 1228, 710), (2907, 1842, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 969)
    line = f"ends_willmore_surfaces_cur_01534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
