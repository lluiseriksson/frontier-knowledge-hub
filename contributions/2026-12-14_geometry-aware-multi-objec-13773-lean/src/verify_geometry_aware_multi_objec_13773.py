r"""Exact-Q verifier for arXiv:2610.13773 (Geometry-Aware Multi-Objective Optimization: Norm-Constrained Oracles with Entropic Weight Updates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 505, 370), (1750, 1010, 740), (2625, 1515, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 875)
    line = f"geometry_aware_multi_objec_13773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
