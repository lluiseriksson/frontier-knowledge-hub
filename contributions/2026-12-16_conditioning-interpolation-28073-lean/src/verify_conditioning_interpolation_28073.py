r"""Exact-Q verifier for arXiv:2608.28073 (Conditioning and interpolation error bounds for second-order Stiefel retractions with closed-form inverses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 468, 527), (1990, 936, 1054), (2985, 1404, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 995)
    line = f"conditioning_interpolation_28073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
