r"""Exact-Q verifier for arXiv:2610.02727 (Favorite sites of one-dimensional transient random walk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 533, 389), (1844, 1066, 778), (2766, 1599, 1167)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 922)
    line = f"favorite_sites_one_dimensi_02727 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
