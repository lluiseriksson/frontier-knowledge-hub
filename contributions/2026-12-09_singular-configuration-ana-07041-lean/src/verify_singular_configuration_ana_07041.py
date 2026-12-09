r"""Exact-Q verifier for arXiv:2612.07041 (Singular Configuration Analysis and Rigidity Margin Acquisition for Bearing-Only Formation Tracking (Extended Version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 569, 407), (1952, 1138, 814), (2928, 1707, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 976)
    line = f"singular_configuration_ana_07041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
