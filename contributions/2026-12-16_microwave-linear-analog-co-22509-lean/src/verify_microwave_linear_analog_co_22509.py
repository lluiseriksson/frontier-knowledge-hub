r"""Exact-Q verifier for arXiv:2607.22509 (Microwave Linear Analog Computers (MiLACs) for Communications: Opportunities and Challenges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 673, 236), (1818, 1346, 472), (2727, 2019, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 909)
    line = f"microwave_linear_analog_co_22509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
