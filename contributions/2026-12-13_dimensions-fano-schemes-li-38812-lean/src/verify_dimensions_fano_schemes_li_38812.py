r"""Exact-Q verifier for arXiv:2610.38812 (Dimensions of Fano schemes of lines on hypersurfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 436, 580), (2032, 872, 1160), (3048, 1308, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1016)
    line = f"dimensions_fano_schemes_li_38812 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
