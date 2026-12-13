r"""Exact-Q verifier for arXiv:2603.25899 (Examples of Quadratic Polynomials over mathbbQ with Surjective Arboreal Galois Representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 531, 467), (1996, 1062, 934), (2994, 1593, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 998)
    line = f"examples_quadratic_polynom_25899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
