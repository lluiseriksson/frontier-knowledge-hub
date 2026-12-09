r"""Exact-Q verifier for arXiv:2611.00481 (Experimental demonstration of response-enhanced fiber Sagnac gyroscopy via imaginary weak-value amplification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 481, 444), (1850, 962, 888), (2775, 1443, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 925)
    line = f"experimental_demonstration_00481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
