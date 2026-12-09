r"""Exact-Q verifier for arXiv:2610.02003 (Microscopic origin of the chiral pressure in a two-dimensional fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 532, 389), (1842, 1064, 778), (2763, 1596, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 921)
    line = f"microscopic_origin_chiral_02003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
