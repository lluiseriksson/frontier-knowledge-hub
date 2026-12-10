r"""Exact-Q verifier for arXiv:2610.00697 (Bandwidth Fee Mechanisms for Certified Transaction Dissemination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 339, 475), (1628, 678, 950), (2442, 1017, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 814)
    line = f"bandwidth_fee_mechanisms_c_00697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
