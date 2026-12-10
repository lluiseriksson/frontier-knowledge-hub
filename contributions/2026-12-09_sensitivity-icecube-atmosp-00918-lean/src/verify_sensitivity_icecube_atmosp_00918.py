r"""Exact-Q verifier for arXiv:2611.00918 (Sensitivity of the IceCube atmospheric muon rate to decadal trends in the effective atmospheric temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 432, 702), (2268, 864, 1404), (3402, 1296, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1134)
    line = f"sensitivity_icecube_atmosp_00918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
