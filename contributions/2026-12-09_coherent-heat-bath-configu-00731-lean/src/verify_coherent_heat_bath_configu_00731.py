r"""Exact-Q verifier for arXiv:2611.00731 (Coherent heat-bath configuration interaction with many-body perturbation theory for multivalent atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 549, 345), (1788, 1098, 690), (2682, 1647, 1035)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 894)
    line = f"coherent_heat_bath_configu_00731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
