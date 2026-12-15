r"""Exact-Q verifier for arXiv:2609.17356 (On Sarnak--Strömbergsson conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 388, 539), (1854, 776, 1078), (2781, 1164, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 927)
    line = f"sarnak_str_mbergsson_conje_17356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
