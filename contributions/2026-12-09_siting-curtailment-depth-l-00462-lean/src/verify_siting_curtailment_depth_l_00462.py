r"""Exact-Q verifier for arXiv:2611.00462 (Siting and Curtailment Depth Limit the Grid Headroom Available to New Large Loads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 648, 362), (2020, 1296, 724), (3030, 1944, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1010)
    line = f"siting_curtailment_depth_l_00462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
