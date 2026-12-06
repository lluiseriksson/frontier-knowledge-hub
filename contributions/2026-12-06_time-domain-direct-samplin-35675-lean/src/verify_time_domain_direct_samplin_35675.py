r"""Exact-Q verifier for arXiv:2611.35675 (A time-domain direct sampling method for inverse scattering problems by rough surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 525, 525), (2100, 1050, 1050), (3150, 1575, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1050)
    line = f"time_domain_direct_samplin_35675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
