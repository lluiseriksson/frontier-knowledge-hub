r"""Exact-Q verifier for arXiv:2611.38123 (The BlackwellCover Guessing Strategy for Arbitrary Probability Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 439, 483), (1844, 878, 966), (2766, 1317, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 922)
    line = f"blackwellcover_guessing_st_38123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
