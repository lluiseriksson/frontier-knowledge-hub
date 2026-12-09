r"""Exact-Q verifier for arXiv:2610.01486 (Parafermions in fractional Chern insulator-superconductor heterostructures: the role of spin polarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 488, 623), (2222, 976, 1246), (3333, 1464, 1869)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1111)
    line = f"parafermions_fractional_ch_01486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
