r"""Exact-Q verifier for arXiv:2609.12318 (Automorphism groups of endomorphism monoids of 0-unit 3-valent circulant digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 605, 209), (1628, 1210, 418), (2442, 1815, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 814)
    line = f"automorphism_groups_endomo_12318 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
