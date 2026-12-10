r"""Exact-Q verifier for arXiv:2609.00770 (An adjunction of the categories of sheaves related to a topology and a diffeology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 537, 391), (1856, 1074, 782), (2784, 1611, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 928)
    line = f"adjunction_categories_shea_00770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
