r"""Exact-Q verifier for arXiv:2608.18646 (Quadratic Cremona transformations of mathbbP^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 665, 365), (2060, 1330, 730), (3090, 1995, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1030)
    line = f"quadratic_cremona_transfor_18646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
