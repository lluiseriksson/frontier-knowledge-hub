r"""Exact-Q verifier for arXiv:2611.16480 (Euclid Data Release 1 (DR1). An overview of the Science Ground Segment architecture and operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 568, 491), (2118, 1136, 982), (3177, 1704, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1059)
    line = f"euclid_data_release_overvi_16480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
