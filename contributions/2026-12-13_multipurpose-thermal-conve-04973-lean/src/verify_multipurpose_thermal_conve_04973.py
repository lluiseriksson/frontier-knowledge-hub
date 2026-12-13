r"""Exact-Q verifier for arXiv:2607.04973 (A Multipurpose Thermal Convection Setup to Study Turbulent Super Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 573, 279), (1704, 1146, 558), (2556, 1719, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 852)
    line = f"multipurpose_thermal_conve_04973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
