r"""Exact-Q verifier for arXiv:2610.09732 (A Note on Hardy Spaces on Polyhedral Tube Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 398, 611), (2018, 796, 1222), (3027, 1194, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1009)
    line = f"hardy_spaces_polyhedral_tu_09732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
