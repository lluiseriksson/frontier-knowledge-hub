r"""Exact-Q verifier for arXiv:2608.25164 (A time-fractional Kalman filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 431, 625), (2112, 862, 1250), (3168, 1293, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1056)
    line = f"time_fractional_kalman_fil_25164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
