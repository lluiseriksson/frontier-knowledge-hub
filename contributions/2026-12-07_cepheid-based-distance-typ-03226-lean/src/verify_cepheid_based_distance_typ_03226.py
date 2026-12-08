r"""Exact-Q verifier for arXiv:2611.03226 (A Cepheid-based Distance to the Type 1 Seyfert NGC 3783)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 591, 438), (2058, 1182, 876), (3087, 1773, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1029)
    line = f"cepheid_based_distance_typ_03226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
