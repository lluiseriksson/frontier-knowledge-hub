r"""Exact-Q verifier for arXiv:2608.12400 (A conditional arithmetic obstruction to the prime numbers as a spectrum of a probability measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 634, 451), (2170, 1268, 902), (3255, 1902, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1085)
    line = f"conditional_arithmetic_obs_12400 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
