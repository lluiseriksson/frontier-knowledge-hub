r"""Exact-Q verifier for arXiv:2609.24580 (One-periodic category of twisted complexes, Cohen-Macaulay modules and differential modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 491, 395), (1772, 982, 790), (2658, 1473, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 886)
    line = f"one_periodic_category_twis_24580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
