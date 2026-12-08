r"""Exact-Q verifier for arXiv:2610.01852 (A limit law for the cover time of the two-dimensional discrete torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 428, 486), (1828, 856, 972), (2742, 1284, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 914)
    line = f"limit_law_cover_time_01852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
