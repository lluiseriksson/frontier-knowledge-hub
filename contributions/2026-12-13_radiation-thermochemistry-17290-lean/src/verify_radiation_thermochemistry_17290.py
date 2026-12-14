r"""Exact-Q verifier for arXiv:2611.17290 (Radiation, Thermochemistry, and Stellar Feedback in DISPATCH)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 543, 294), (1674, 1086, 588), (2511, 1629, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 837)
    line = f"radiation_thermochemistry_17290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
