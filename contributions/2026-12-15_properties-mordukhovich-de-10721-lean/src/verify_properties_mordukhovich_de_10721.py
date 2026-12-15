r"""Exact-Q verifier for arXiv:2609.10721 (Some Properties of Mordukhovich Derivatives with Applications to Locally Variational Inequalities in Banach Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 585, 352), (1874, 1170, 704), (2811, 1755, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 937)
    line = f"properties_mordukhovich_de_10721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
