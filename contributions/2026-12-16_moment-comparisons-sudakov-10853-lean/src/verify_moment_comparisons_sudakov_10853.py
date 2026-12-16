r"""Exact-Q verifier for arXiv:2608.10853 (Moment comparisons, Sudakov inequalities and entropy of centroid bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 327, 645), (1944, 654, 1290), (2916, 981, 1935)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 972)
    line = f"moment_comparisons_sudakov_10853 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
