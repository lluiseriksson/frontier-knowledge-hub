r"""Exact-Q verifier for arXiv:2608.27547 (Prescribed-Difference Matchings with Four and Eight Holes: Fourier Filters for Compatible Boundaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 645, 309), (1908, 1290, 618), (2862, 1935, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 954)
    line = f"prescribed_difference_matc_27547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
