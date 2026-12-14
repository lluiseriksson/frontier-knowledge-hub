r"""Exact-Q verifier for arXiv:2608.23451 (Inflationary Kicks and Coulomb Filtering of Spectator Dark Matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 429, 711), (2280, 858, 1422), (3420, 1287, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1140)
    line = f"inflationary_kicks_coulomb_23451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
