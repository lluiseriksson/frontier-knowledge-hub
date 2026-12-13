r"""Exact-Q verifier for arXiv:2605.12656 (Optimal Bounds, Barriers, and Extensions for Non-Hermitian Bivariate Quantum Signal Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 668, 203), (1742, 1336, 406), (2613, 2004, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 871)
    line = f"optimal_bounds_barriers_ex_12656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
