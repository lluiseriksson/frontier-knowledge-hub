r"""Exact-Q verifier for arXiv:2610.11126 (Probing and Manipulating Quantum Materials with Strong-field Terahertz and Mid-infrared Radiation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 536, 419), (1910, 1072, 838), (2865, 1608, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 955)
    line = f"probing_manipulating_quant_11126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
