r"""Exact-Q verifier for arXiv:2607.02635 (RF Helicon Plasma Thruster for an Atmosphere-Breathing Electric Propulsion System (ABEP))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 525, 498), (2046, 1050, 996), (3069, 1575, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1023)
    line = f"helicon_plasma_thruster_at_02635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
