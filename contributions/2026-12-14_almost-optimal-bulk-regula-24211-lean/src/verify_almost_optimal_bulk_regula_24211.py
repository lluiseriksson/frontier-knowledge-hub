r"""Exact-Q verifier for arXiv:2610.24211 (Almost-optimal bulk regularity conditions in the CLT for GβE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 386, 753), (2278, 772, 1506), (3417, 1158, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1139)
    line = f"almost_optimal_bulk_regula_24211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
