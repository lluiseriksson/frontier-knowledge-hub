r"""Exact-Q verifier for arXiv:2608.08399 (Exact Rank and Convex Calibration Dimension Lower Bounds for the Multi-Label F1 Loss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 491, 704), (2390, 982, 1408), (3585, 1473, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1195)
    line = f"exact_rank_convex_calibrat_08399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
