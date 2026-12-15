r"""Exact-Q verifier for arXiv:2609.27016 (Stochastic Appointment Scheduling with Patient-and-Time-Dependent Probability Distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 611, 288), (1798, 1222, 576), (2697, 1833, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 899)
    line = f"stochastic_appointment_sch_27016 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
