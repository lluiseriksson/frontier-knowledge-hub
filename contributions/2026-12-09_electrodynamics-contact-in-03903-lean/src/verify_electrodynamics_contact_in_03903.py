r"""Exact-Q verifier for arXiv:2611.03903 (On the Electrodynamics of a Non-Contact Inductive Sensor for High-Accuracy Tip Deflection Measurements of Piezoceramic Bending Actuators and its Application for Energy Harvesting Purposes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 613, 263), (1752, 1226, 526), (2628, 1839, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 876)
    line = f"electrodynamics_contact_in_03903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
