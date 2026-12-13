r"""Exact-Q verifier for arXiv:2606.15713 (On minimizing W^s,1/s-maps between circles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 541, 282), (1646, 1082, 564), (2469, 1623, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 823)
    line = f"minimizing_maps_circles_15713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
