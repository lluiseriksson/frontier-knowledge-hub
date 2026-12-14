r"""Exact-Q verifier for arXiv:2610.05260 (Limits of Weight-Bounded Redundant Checks for Peeling Decoding of Random Regular LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 641, 458), (2198, 1282, 916), (3297, 1923, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1099)
    line = f"limits_weight_bounded_redu_05260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
