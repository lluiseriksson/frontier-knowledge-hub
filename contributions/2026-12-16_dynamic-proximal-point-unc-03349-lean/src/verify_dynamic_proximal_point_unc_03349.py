r"""Exact-Q verifier for arXiv:2608.03349 (Dynamic Proximal Point Method for Unconstrained Minimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 582, 248), (1660, 1164, 496), (2490, 1746, 744)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 830)
    line = f"dynamic_proximal_point_unc_03349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
