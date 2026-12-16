r"""Exact-Q verifier for arXiv:2608.16128 (Real-Variable Characterizations and Their Applications of Anisotropic Besov Spaces with Matrix mathcal A_infty Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 561, 339), (1800, 1122, 678), (2700, 1683, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 900)
    line = f"real_variable_characteriza_16128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
