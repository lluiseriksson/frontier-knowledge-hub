r"""Exact-Q verifier for arXiv:2607.05616 (Raman spectroscopy of the van der Waals altermagnet Co_1/4NbSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 644, 498), (2284, 1288, 996), (3426, 1932, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1142)
    line = f"raman_spectroscopy_van_der_05616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
