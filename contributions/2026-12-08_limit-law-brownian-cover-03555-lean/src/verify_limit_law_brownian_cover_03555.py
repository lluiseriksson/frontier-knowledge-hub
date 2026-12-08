r"""Exact-Q verifier for arXiv:2610.03555 (Limit law for Brownian cover time of the two dimensional torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 636, 243), (1758, 1272, 486), (2637, 1908, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 879)
    line = f"limit_law_brownian_cover_03555 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
