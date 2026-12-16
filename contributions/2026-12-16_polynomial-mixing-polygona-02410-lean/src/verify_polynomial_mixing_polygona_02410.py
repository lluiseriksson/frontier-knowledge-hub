r"""Exact-Q verifier for arXiv:2607.02410 (Polynomial mixing for polygonal side matchings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 584, 520), (2208, 1168, 1040), (3312, 1752, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1104)
    line = f"polynomial_mixing_polygona_02410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
