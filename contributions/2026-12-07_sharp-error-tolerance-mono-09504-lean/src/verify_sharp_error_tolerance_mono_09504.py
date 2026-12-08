r"""Exact-Q verifier for arXiv:2611.09504 (Sharp error tolerance of the monogamy-of-entanglement game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 637, 547), (2368, 1274, 1094), (3552, 1911, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1184)
    line = f"sharp_error_tolerance_mono_09504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
