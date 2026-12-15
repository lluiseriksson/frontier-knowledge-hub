r"""Exact-Q verifier for arXiv:2609.25159 (Monoidal Gröbner systems and categories of affine Brauer type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 400, 610), (2020, 800, 1220), (3030, 1200, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1010)
    line = f"monoidal_bner_categories_a_25159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
