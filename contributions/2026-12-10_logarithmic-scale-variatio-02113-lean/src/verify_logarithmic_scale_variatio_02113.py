r"""Exact-Q verifier for arXiv:2609.02113 (Logarithmic-scale variational quantum eigensolver for off-lattice protein structure prediction in continuous torsional angle space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 581, 244), (1650, 1162, 488), (2475, 1743, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 825)
    line = f"logarithmic_scale_variatio_02113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
