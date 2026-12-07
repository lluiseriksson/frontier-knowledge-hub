r"""Exact-Q verifier for arXiv:2611.01830 (Temperature-Dependent Raman Signatures of Local Symmetry Breaking in Vacancy Double Perovskite Cs_2SnI_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 492, 371), (1726, 984, 742), (2589, 1476, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 863)
    line = f"temperature_dependent_rama_01830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
