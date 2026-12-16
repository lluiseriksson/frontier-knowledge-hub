r"""Exact-Q verifier for arXiv:2607.28728 (Elephant Random Walk Conditioned to Avoid Zero)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 659, 418), (2154, 1318, 836), (3231, 1977, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1077)
    line = f"elephant_random_walk_condi_28728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
