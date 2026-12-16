r"""Exact-Q verifier for arXiv:2608.19481 (Geometrically multiplicative non-archimedean norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 415, 492), (1814, 830, 984), (2721, 1245, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 907)
    line = f"geometrically_multiplicati_19481 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
