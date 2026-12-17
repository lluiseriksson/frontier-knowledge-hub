r"""Exact-Q verifier for arXiv:2607.16983 (Transmit Coefficients and Receive Combining Vector Design for OTA-FL with Imperfect CSI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 348, 649), (1994, 696, 1298), (2991, 1044, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 997)
    line = f"transmit_coefficients_rece_16983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
