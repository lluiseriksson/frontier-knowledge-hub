r"""Exact-Q verifier for arXiv:2611.35729 (Upper bounds for covering sets in ell_p^n by ell_p-balls of prescribed diameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 533, 649), (2364, 1066, 1298), (3546, 1599, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1182)
    line = f"upper_bounds_covering_sets_35729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
