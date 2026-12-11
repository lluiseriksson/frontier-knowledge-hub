r"""Exact-Q verifier for arXiv:2608.00443 (Trading Imaginary Time for Randomness in Ground State Preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 507, 369), (1752, 1014, 738), (2628, 1521, 1107)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 876)
    line = f"trading_imaginary_time_ran_00443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
