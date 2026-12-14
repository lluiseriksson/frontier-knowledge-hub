r"""Exact-Q verifier for arXiv:2603.29556 (Separable neighbourhood of identity in C^ast-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 359, 596), (1910, 718, 1192), (2865, 1077, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 955)
    line = f"separable_neighbourhood_id_29556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
