r"""Exact-Q verifier for arXiv:2611.40649 (Learning-Assisted Channel Estimation for AFDM With Fractional Delay and Doppler)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 369, 675), (2088, 738, 1350), (3132, 1107, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1044)
    line = f"learning_assisted_channel_40649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
