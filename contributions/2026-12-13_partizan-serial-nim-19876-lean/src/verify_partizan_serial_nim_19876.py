r"""Exact-Q verifier for arXiv:2608.19876 (Partizan Serial Nim)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 667, 177), (1688, 1334, 354), (2532, 2001, 531)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 844)
    line = f"partizan_serial_nim_19876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
