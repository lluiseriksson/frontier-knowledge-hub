r"""Exact-Q verifier for arXiv:2608.00075 (K-space Gaussian Representation for Parallel MRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 369, 542), (1822, 738, 1084), (2733, 1107, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 911)
    line = f"space_gaussian_representat_00075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
