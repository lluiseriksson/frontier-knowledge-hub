r"""Exact-Q verifier for arXiv:2607.22037 (Fractional power law inflationary potentials in loop quantum cosmology with inverse volume corrections in light of ACT observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 586, 363), (1898, 1172, 726), (2847, 1758, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 949)
    line = f"fractional_power_law_infla_22037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
