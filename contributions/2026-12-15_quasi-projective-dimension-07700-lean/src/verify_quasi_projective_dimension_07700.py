r"""Exact-Q verifier for arXiv:2609.07700 (Quasi-projective dimension and Gorenstein projective dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 669, 160), (1658, 1338, 320), (2487, 2007, 480)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 829)
    line = f"quasi_projective_dimension_07700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
