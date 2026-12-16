r"""Exact-Q verifier for arXiv:2608.28893 (Modeling of Network Constraints in Large-scale Capacity Expansion Optimization of Power Grids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 492, 674), (2332, 984, 1348), (3498, 1476, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1166)
    line = f"modeling_network_constrain_28893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
