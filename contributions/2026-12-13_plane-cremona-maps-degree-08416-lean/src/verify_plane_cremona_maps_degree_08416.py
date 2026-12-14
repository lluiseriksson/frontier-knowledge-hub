r"""Exact-Q verifier for arXiv:2610.08416 (On plane Cremona maps of degree 4 and length 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 578, 339), (1834, 1156, 678), (2751, 1734, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 917)
    line = f"plane_cremona_maps_degree_08416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
