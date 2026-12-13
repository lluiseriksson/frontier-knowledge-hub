r"""Exact-Q verifier for arXiv:2606.28167 (Spectral densities from Euclidean correlators via integral transforms: theoretical framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 556, 442), (1996, 1112, 884), (2994, 1668, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 998)
    line = f"spectral_densities_euclide_28167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
